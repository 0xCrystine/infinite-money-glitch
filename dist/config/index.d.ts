/**
 * 全局配置 — 网络、代币、池子地址
 */
export declare const SUI_RPC: string;
export declare const COINS: {
    readonly SUI: "0x2::sui::SUI";
    readonly USDC: "0xdba34672e30cb065b1f93e3ab55318768fd6fef66c15942c9f7cb846e2f900e7::usdc::USDC";
    readonly WETH: "0xaf8cd5edc19c4512f4259f0bee101a40d41ebed738ade5874359610ef8eeced5::coin::COIN";
    readonly CETUS: "0x06864a6f921804860930db6ddbe2e16acdf8504495ea7481637a1c8b9a8fe54b::cetus::CETUS";
    readonly USDT: "0xc060006111016b8a020ad5b33834984a437aaa7d3c74c18e09a95d48aceab08c::coin::COIN";
};
export declare const COIN_SYMBOLS: Record<string, string>;
export declare function coinSymbol(coinType: string): string;
export declare const DECIMALS: Record<string, number>;
export declare const CETUS: {
    readonly PACKAGE: "0x70285592c97965e811e0c6f98dccc3a9c2b4ad854b3594faab9597ada267b860";
    readonly GLOBAL_CONFIG: "0xdaa46292632c3c4d8f31f23ea0f9b36a28ff3677e9684980e4438403a67a3d8f";
    readonly SUI_USDC_POOL: "0x455cf8d2ac91e7cb883f515874af750ed3cd18195c970b7a2d46235ac2b0c388";
};
/** Cetus 池子配置 — 多个交易对 */
export interface CetusPoolConfig {
    poolId: string;
    coinA: string;
    coinB: string;
    label: string;
}
export declare const CETUS_POOLS: CetusPoolConfig[];
export declare const TURBOS: {
    readonly PACKAGE: "0x91bfbc386a41afcfd9b2533058d7e915a1d3829089cc268ff4333d54d6339ca1";
    readonly VERSIONED: "0xf1cf0e81048df168ebeb1b8571f4b577f7f8f6ab1c6aafef47a5f38d7c809bca";
    readonly SUI_USDC_POOL: "0x5eb2dfcdd1b15d2021328258f6d5ec081e9a0cdcfa9e13a0eaeb9b5f7505ca78";
    readonly FEE_TYPE: "0x91bfbc386a41afcfd9b2533058d7e915a1d3829089cc268ff4333d54d6339ca1::fee2500bps::FEE2500BPS";
};
export declare const DEEPBOOK: {
    readonly PACKAGE: "0xdee9bc4ee1d22e9fa08789edff9b2b23a64fae3f1d0b67f6392318497e7a3773";
    readonly SUI_USDC_POOL: "0x18d871e3c3da99046dfc0d3de612c5d88859bc03b8f0568571c2e76f0b86f46e";
};
export declare const ARBITRAGE: {
    /** 最小利润阈值 (USD) — 扣除 gas 后净利润必须 > 此值 */
    readonly MIN_PROFIT_USD: 0.01;
    /** 默认交易量 (SUI, 人类可读单位) */
    readonly DEFAULT_TRADE_AMOUNT_SUI: 2;
    /** 最大单笔交易额 (SUI) — 安全限制 */
    readonly MAX_TRADE_AMOUNT_SUI: 5;
    /** 滑点容忍度 (bps, 1 bp = 0.01%) — 0.5% = 50 bps */
    readonly SLIPPAGE_BPS: 50;
    /** 轮询间隔 (ms) */
    readonly POLL_INTERVAL_MS: 3000;
    /** Gas 预算 (MIST) */
    readonly GAS_BUDGET: 50000000;
    /** 预估 gas 成本 (MIST) */
    readonly ESTIMATED_GAS_COST: 10000000;
    /** 三角套利最小乘积偏差 (e.g. 1.001 = 0.1%) */
    readonly TRIANGULAR_MIN_DEVIATION: 1.0005;
};
export declare const WALLET_ADDRESS = "0xb00dac33f162b74158925984bd2ff6e2112ad23e3f6de1dda80bcbc6b797c620";
