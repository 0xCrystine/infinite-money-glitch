/**
 * PTB (Programmable Transaction Block) 构建器
 *
 * 构建原子化跨 DEX swap 交易：
 * 1. 在低价 DEX 用 SUI 买入 USDC (swap_a2b)
 * 2. 在高价 DEX 用 USDC 买回 SUI (swap_b2a)
 * 3. 两步在同一 PTB 内完成 — 如果最终亏损，整笔交易原子回滚
 *
 * 支持的 DEX: Cetus CLMM, Turbos CLMM
 */
import { Transaction } from '@mysten/sui/transactions';
import { ArbitrageOpportunity } from '../datasources/types.js';
/**
 * 为套利机会构建完整的 PTB (原子化交易)
 *
 * 流程:
 * 1. splitCoins 从 gas coin 分出交易所需的 SUI
 * 2. Step 1: 在 buyFrom DEX 用 SUI 买 USDC (swap_a2b)
 * 3. Step 2: 在 sellTo DEX 用 USDC 买回 SUI (swap_b2a)
 * 4. 将获得的 SUI 归还给发送者
 *
 * 原子性保证: 如果任何一步失败，整笔交易回滚，不会损失资金
 */
export declare function buildArbitragePTB(opp: ArbitrageOpportunity, senderAddress: string): Transaction;
/**
 * 对 PTB 执行 dry run (devInspectTransactionBlock 模拟执行)
 *
 * 在提交真实交易前，先模拟确认:
 * 1. 交易能成功执行
 * 2. Gas 成本在预期范围内
 * 3. 输出金额满足利润要求
 */
export declare function dryRunArbitrage(client: any, // SuiJsonRpcClient
tx: Transaction, senderAddress: string): Promise<{
    success: boolean;
    gasUsed: string;
    gasMist: bigint;
    error?: string;
}>;
