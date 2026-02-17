/**
 * 钱包管理 — 加载密钥、签名并执行交易
 *
 * 安全措施:
 * - 助记词从加密文件动态解密，不存储在内存中
 * - 私钥仅在签名时短暂存在
 */
import { Ed25519Keypair } from '@mysten/sui/keypairs/ed25519';
import { Transaction } from '@mysten/sui/transactions';
/**
 * 从加密文件加载钱包 keypair
 * 助记词存储在 /root/.openclaw/secrets/sui-wallet.enc (AES-256-CBC 加密)
 */
export declare function loadWallet(): Ed25519Keypair;
/**
 * 获取钱包地址
 */
export declare function getWalletAddress(keypair: Ed25519Keypair): string;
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
export declare function signAndExecuteTransaction(client: any, // SuiJsonRpcClient
tx: Transaction, senderAddress: string): Promise<{
    success: boolean;
    digest?: string;
    gasUsed?: string;
    error?: string;
}>;
