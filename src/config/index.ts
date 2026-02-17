/**
 * 全局配置 — 网络、代币、池子地址
 */

// === 网络配置 ===
export const SUI_RPC = process.env.SUI_RPC || 'https://fullnode.mainnet.sui.io:443';

// === 代币类型（Move type 全名）===
export const COINS = {
  SUI: '0x2::sui::SUI',
  USDC: '0xdba34672e30cb065b1f93e3ab55318768fd6fef66c15942c9f7cb846e2f900e7::usdc::USDC',
  WETH: '0xaf8cd5edc19c4512f4259f0bee101a40d41ebed738ade5874359610ef8eeced5::coin::COIN',
  CETUS: '0x06864a6f921804860930db6ddbe2e16acdf8504495ea7481637a1c8b9a8fe54b::cetus::CETUS',
  USDT: '0xc060006111016b8a020ad5b33834984a437aaa7d3c74c18e09a95d48aceab08c::coin::COIN',
} as const;

// === 代币符号映射 (用于显示) ===
export const COIN_SYMBOLS: Record<string, string> = {
  [COINS.SUI]: 'SUI',
  [COINS.USDC]: 'USDC',
  [COINS.WETH]: 'WETH',
  [COINS.CETUS]: 'CETUS',
  [COINS.USDT]: 'USDT',
};

export function coinSymbol(coinType: string): string {
  return COIN_SYMBOLS[coinType] || coinType.split('::').pop() || coinType.slice(0, 8);
}

// === 代币精度 ===
export const DECIMALS: Record<string, number> = {
  [COINS.SUI]: 9,
  [COINS.USDC]: 6,
  [COINS.WETH]: 8,
  [COINS.CETUS]: 9,
  [COINS.USDT]: 6,
};

// === Cetus CLMM 合约地址 ===
export const CETUS = {
  PACKAGE: '0x70285592c97965e811e0c6f98dccc3a9c2b4ad854b3594faab9597ada267b860',
  GLOBAL_CONFIG: '0xdaa46292632c3c4d8f31f23ea0f9b36a28ff3677e9684980e4438403a67a3d8f',
  SUI_USDC_POOL: '0x455cf8d2ac91e7cb883f515874af750ed3cd18195c970b7a2d46235ac2b0c388',
} as const;

/** Cetus 池子配置 — 多个交易对 */
export interface CetusPoolConfig {
  poolId: string;
  coinA: string;  // coin_a type
  coinB: string;  // coin_b type
  label: string;
}

export const CETUS_POOLS: CetusPoolConfig[] = [
  {
    poolId: '0x455cf8d2ac91e7cb883f515874af750ed3cd18195c970b7a2d46235ac2b0c388',
    coinA: COINS.SUI,
    coinB: COINS.USDC,
    label: 'SUI/USDC',
  },
  {
    poolId: '0x2e041f3fd93646dcc877f783c1f2b7fa62d30271bdef1f21ef002cebf857bded',
    coinA: COINS.CETUS,
    coinB: COINS.SUI,
    label: 'CETUS/SUI',
  },
  {
    poolId: '0x238f7e4648e62751de29c982cbf639b4225547c31db7bd866982d7d56fc2c7a8',
    coinA: COINS.USDC,
    coinB: COINS.CETUS,
    label: 'USDC/CETUS',
  },
];

// === Turbos Finance CLMM 合约地址 ===
export const TURBOS = {
  PACKAGE: '0x91bfbc386a41afcfd9b2533058d7e915a1d3829089cc268ff4333d54d6339ca1',
  VERSIONED: '0xf1cf0e81048df168ebeb1b8571f4b577f7f8f6ab1c6aafef47a5f38d7c809bca',
  SUI_USDC_POOL: '0x5eb2dfcdd1b15d2021328258f6d5ec081e9a0cdcfa9e13a0eaeb9b5f7505ca78',
  FEE_TYPE: '0x91bfbc386a41afcfd9b2533058d7e915a1d3829089cc268ff4333d54d6339ca1::fee2500bps::FEE2500BPS',
} as const;

// === DeepBook V3 ===
export const DEEPBOOK = {
  PACKAGE: '0xdee9bc4ee1d22e9fa08789edff9b2b23a64fae3f1d0b67f6392318497e7a3773',
  SUI_USDC_POOL: '0x18d871e3c3da99046dfc0d3de612c5d88859bc03b8f0568571c2e76f0b86f46e',
} as const;

// === 套利参数 ===
export const ARBITRAGE = {
  /** 最小利润阈值 (USD) — 扣除 gas 后净利润必须 > 此值 */
  MIN_PROFIT_USD: 0.01,
  /** 默认交易量 (SUI, 人类可读单位) */
  DEFAULT_TRADE_AMOUNT_SUI: 2,
  /** 最大单笔交易额 (SUI) — 安全限制 */
  MAX_TRADE_AMOUNT_SUI: 5,
  /** 滑点容忍度 (bps, 1 bp = 0.01%) — 0.5% = 50 bps */
  SLIPPAGE_BPS: 50,
  /** 轮询间隔 (ms) */
  POLL_INTERVAL_MS: 3000,
  /** Gas 预算 (MIST) */
  GAS_BUDGET: 50_000_000, // 0.05 SUI
  /** 预估 gas 成本 (MIST) */
  ESTIMATED_GAS_COST: 10_000_000, // 0.01 SUI
  /** 三角套利最小乘积偏差 (e.g. 1.001 = 0.1%) */
  TRIANGULAR_MIN_DEVIATION: 1.0005,
} as const;

// === 钱包 ===
export const WALLET_ADDRESS = '0xb00dac33f162b74158925984bd2ff6e2112ad23e3f6de1dda80bcbc6b797c620';
