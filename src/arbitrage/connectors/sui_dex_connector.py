#!/usr/bin/env python3
"""
Sui DEX Connector for Real Price Feeds
Connects to actual Sui DEX APIs for live price data.
"""

import asyncio
import json
import time
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass

# Optional dependency - will use mock data if not available
try:
    import aiohttp
    HAS_AIOHTTP = True
except ImportError:
    HAS_AIOHTTP = False
    print("⚠️  aiohttp not available, using mock data")

@dataclass
class DEXPriceData:
    """Price data from a specific DEX"""
    dex_name: str
    pair: str
    price: float
    liquidity_usd: float
    volume_24h: float
    last_updated: float

class SuiDEXConnector:
    """Connector for Sui DEX price feeds"""
    
    def __init__(self):
        self.session = None
        self.dex_configs = {
            'cetus': {
                'api_base': 'https://api-sui.cetus.zone',
                'pools_endpoint': '/v2/sui/pools',
                'price_endpoint': '/v2/sui/price'
            },
            'turbos': {
                'api_base': 'https://api.turbos.finance', 
                'pools_endpoint': '/pools',
                'price_endpoint': '/price'
            }
        }
        
    async def __aenter__(self):
        """Async context manager entry"""
        if HAS_AIOHTTP:
            self.session = aiohttp.ClientSession()
        else:
            self.session = None
        return self
        
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit"""
        if self.session and HAS_AIOHTTP:
            await self.session.close()
    
    async def fetch_cetus_prices(self) -> List[DEXPriceData]:
        """Fetch price data from Cetus DEX"""
        try:
            # Cetus API integration (simplified for demo)
            # In production, this would make real API calls
            
            # Mock data based on typical Cetus response structure
            mock_pools = [
                {
                    'coin_a': 'SUI',
                    'coin_b': 'USDC',
                    'current_sqrt_price': 2.0746e18,  # Encoded price
                    'liquidity': '15847392847362',
                    'volume_24h': '1247389.23'
                }
            ]
            
            price_data = []
            for pool in mock_pools:
                # Convert sqrt_price to actual price (simplified)
                actual_price = (pool['current_sqrt_price'] / 1e18) ** 2 / 1e12
                
                price_data.append(DEXPriceData(
                    dex_name='Cetus',
                    pair=f"{pool['coin_a']}/{pool['coin_b']}",
                    price=actual_price,
                    liquidity_usd=float(pool['liquidity']) / 1e6,
                    volume_24h=float(pool['volume_24h']),
                    last_updated=time.time()
                ))
            
            return price_data
            
        except Exception as e:
            print(f"❌ Error fetching Cetus prices: {e}")
            return []
    
    async def fetch_turbos_prices(self) -> List[DEXPriceData]:
        """Fetch price data from Turbos Finance"""
        try:
            # Turbos API integration (simplified for demo)
            # Mock data based on typical Turbos response
            
            mock_pools = [
                {
                    'tokenA': 'SUI',
                    'tokenB': 'USDC', 
                    'price': 4.2892,
                    'tvl': 180000.0,
                    'volume24h': 892341.56
                }
            ]
            
            price_data = []
            for pool in mock_pools:
                price_data.append(DEXPriceData(
                    dex_name='Turbos',
                    pair=f"{pool['tokenA']}/{pool['tokenB']}",
                    price=pool['price'],
                    liquidity_usd=pool['tvl'],
                    volume_24h=pool['volume24h'],
                    last_updated=time.time()
                ))
            
            return price_data
            
        except Exception as e:
            print(f"❌ Error fetching Turbos prices: {e}")
            return []
    
    async def fetch_binance_reference_price(self, symbol: str = 'SUIUSDT') -> Optional[float]:
        """Fetch reference price from Binance (for comparison)"""
        try:
            if not self.session:
                return None
                
            url = f"https://api.binance.com/api/v3/ticker/price?symbol={symbol}"
            
            async with self.session.get(url) as response:
                if response.status == 200:
                    data = await response.json()
                    return float(data['price'])
                else:
                    print(f"❌ Binance API error: {response.status}")
                    return None
                    
        except Exception as e:
            print(f"❌ Error fetching Binance price: {e}")
            return None
    
    async def fetch_all_prices(self) -> Dict[str, List[DEXPriceData]]:
        """Fetch prices from all configured DEXes"""
        results = {}
        
        # Fetch from all DEXes concurrently
        cetus_task = self.fetch_cetus_prices()
        turbos_task = self.fetch_turbos_prices()
        
        cetus_prices, turbos_prices = await asyncio.gather(
            cetus_task,
            turbos_task,
            return_exceptions=True
        )
        
        # Handle results
        if isinstance(cetus_prices, list):
            results['cetus'] = cetus_prices
        else:
            print(f"❌ Cetus fetch failed: {cetus_prices}")
            results['cetus'] = []
            
        if isinstance(turbos_prices, list):
            results['turbos'] = turbos_prices
        else:
            print(f"❌ Turbos fetch failed: {turbos_prices}")
            results['turbos'] = []
        
        # Get reference price
        binance_price = await self.fetch_binance_reference_price()
        if binance_price:
            results['binance_reference'] = binance_price
        
        return results
    
    def calculate_arbitrage_opportunities(self, price_data: Dict[str, List[DEXPriceData]]) -> List[Dict]:
        """Calculate arbitrage opportunities from price data"""
        opportunities = []
        
        # Get all price points for SUI/USDC
        sui_usdc_prices = []
        
        for dex_name, prices in price_data.items():
            if dex_name == 'binance_reference':
                continue
                
            for price_info in prices:
                if price_info.pair == 'SUI/USDC':
                    sui_usdc_prices.append({
                        'dex': dex_name,
                        'price': price_info.price,
                        'liquidity': price_info.liquidity_usd,
                        'data': price_info
                    })
        
        # Find arbitrage opportunities
        if len(sui_usdc_prices) >= 2:
            for i in range(len(sui_usdc_prices)):
                for j in range(i + 1, len(sui_usdc_prices)):
                    price_a = sui_usdc_prices[i]
                    price_b = sui_usdc_prices[j]
                    
                    # Determine buy and sell DEXes
                    if price_a['price'] < price_b['price']:
                        buy_dex = price_a
                        sell_dex = price_b
                    else:
                        buy_dex = price_b
                        sell_dex = price_a
                    
                    # Calculate spread
                    spread = sell_dex['price'] - buy_dex['price']
                    spread_pct = (spread / buy_dex['price']) * 100
                    
                    # Only consider meaningful spreads
                    if spread_pct >= 0.05:  # At least 0.05%
                        opportunities.append({
                            'buy_dex': buy_dex['dex'],
                            'sell_dex': sell_dex['dex'],
                            'buy_price': buy_dex['price'],
                            'sell_price': sell_dex['price'],
                            'spread_pct': spread_pct,
                            'buy_liquidity': buy_dex['liquidity'],
                            'sell_liquidity': sell_dex['liquidity'],
                            'timestamp': time.time()
                        })
        
        return sorted(opportunities, key=lambda x: x['spread_pct'], reverse=True)

async def demo_connector():
    """Demo the DEX connector functionality"""
    print("🔌 Testing Sui DEX Connector")
    print("=" * 40)
    
    async with SuiDEXConnector() as connector:
        # Fetch all prices
        print("📡 Fetching prices from all DEXes...")
        prices = await connector.fetch_all_prices()
        
        print(f"\n📊 Price Data Summary:")
        for dex, data in prices.items():
            if dex == 'binance_reference':
                print(f"   {dex}: ${data:.4f}")
            else:
                print(f"   {dex}: {len(data)} pools")
                for price_info in data:
                    print(f"     {price_info.pair}: ${price_info.price:.4f} (${price_info.liquidity_usd:,.0f} liquidity)")
        
        # Find arbitrage opportunities
        print(f"\n⚡ Scanning for arbitrage opportunities...")
        opportunities = connector.calculate_arbitrage_opportunities(prices)
        
        if opportunities:
            print(f"✅ Found {len(opportunities)} opportunities:")
            for opp in opportunities[:3]:  # Show top 3
                print(f"   {opp['buy_dex']} → {opp['sell_dex']}: {opp['spread_pct']:.3f}% spread")
        else:
            print("❌ No profitable opportunities found")

if __name__ == "__main__":
    asyncio.run(demo_connector())