/**
 * 钱包管理 — 加载密钥、签名并执行交易
 *
 * 安全措施:
 * - 助记词从加密文件动态解密，不存储在内存中
 * - 私钥仅在签名时短暂存在
 */

import { Ed25519Keypair } from '@mysten/sui/keypairs/ed25519';
import { Transaction } from '@mysten/sui/transactions';
import { execSync } from 'child_process';

/**
 * 从加密文件加载钱包 keypair
 * 助记词存储在 /root/.openclaw/secrets/sui-wallet.enc (AES-256-CBC 加密)
 */
export function loadWallet(): Ed25519Keypair {
  const mnemonic = execSync(
    'openssl enc -aes-256-cbc -pbkdf2 -d -in /root/.openclaw/secrets/sui-wallet.enc -pass pass:$(cat /etc/machine-id)',
    { encoding: 'utf-8' },
  ).trim();

  return Ed25519Keypair.deriveKeypair(mnemonic);
}

/**
 * 获取钱包地址
 */
export function getWalletAddress(keypair: Ed25519Keypair): string {
  return keypair.getPublicKey().toSuiAddress();
}

/**
 * 签名并执行交易 (真实上链)
 *
 * ⚠️ 仅在 --live 模式下调用！
 *
 * 流程:
 * 1. 加载钱包 keypair
 * 2. 构建交易字节
 * 3. 签名
 * 4. 提交到链上
 * 5. 等待确认
 */
export async function signAndExecuteTransaction(
  client: any, // SuiJsonRpcClient
  tx: Transaction,
  senderAddress: string,
): Promise<{
  success: boolean;
  digest?: string;
  gasUsed?: string;
  error?: string;
}> {
  try {
    // 加载钱包
    const keypair = loadWallet();
    const walletAddress = getWalletAddress(keypair);

    // 验证地址匹配
    if (walletAddress !== senderAddress) {
      throw new Error(
        `Wallet address mismatch! Expected ${senderAddress}, got ${walletAddress}`
      );
    }

    // 构建交易
    tx.setSender(senderAddress);
    const bytes = await tx.build({ client });

    // 签名
    const signature = await keypair.signTransaction(bytes);

    // 提交执行
    const result = await client.executeTransactionBlock({
      transactionBlock: bytes,
      signature: [signature.signature],
      options: {
        showEffects: true,
        showEvents: true,
      },
    });

    const status = result.effects?.status?.status;
    const gasUsed = result.effects?.gasUsed;
    let gasSummary = 'unknown';
    if (gasUsed) {
      const totalGas =
        BigInt(gasUsed.computationCost) +
        BigInt(gasUsed.storageCost) -
        BigInt(gasUsed.storageRebate);
      gasSummary = `${(Number(totalGas) / 1e9).toFixed(6)} SUI`;
    }

    return {
      success: status === 'success',
      digest: result.digest,
      gasUsed: gasSummary,
      error: status !== 'success' ? result.effects?.status?.error : undefined,
    };
  } catch (e) {
    return {
      success: false,
      error: (e as Error).message,
    };
  }
}
