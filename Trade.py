<div className="space-y-3">
              {Object.entries(marketData).map(([symbol, data]) => (
                <div key={symbol} className="bg-slate-700/50 rounded-lg p-3 border border-slate-600">
                  <div className="flex justify-between items-center mb-2">
                    <div className="flex items-center gap-2">
                      <span className="text-white font-bold">{symbol.replace('USDT', '/USDT')}</span>
                      <div className={`w-2 h-2 rounded-full ${
                        Date.now() - data.lastUpdate < 2000 ? 'bg-green-400' : 'bg-red-400'
                      }`}></div>
                    </div>
                    <span className={`text-sm font-bold ${
                      data.change24h >= 0 ? 'text-green-400' : 'text-red-400'
                    }`}>
                      {data.change24h >= 0 ? '+' : ''}{data.change24h.toFixed(2)}%
                    </span>
                  </div>
                  
                  <div className="text-lg font-bold text-white mb-1">
                    {formatPrice(data.price)}
                  </div>
                  
                  <div className="grid grid-cols-2 gap-2 text-xs text-slate-300">
                    <div>H: {formatPrice(data.high24h)}</div>
                    <div>L: {formatPrice(data.low24h)}</div>
                    <div>Bid: {formatPrice(data.bid)}</div>
                    <div>Ask: {formatPrice(data.ask)}</div>
                  </div>
                  
                  <div className="mt-2 pt-2 border-t border-slate-600">
                    <div className="flex justify-between text-xs">
                      <span className="text-slate-400">Volume 24h</span>
                      <span className="text-cyan-400">{(data.volume24h / 1e9).toFixed(2)}B</span>
                    </div>
                    <div className="flex justify-between text-xs mt-1">
                      <span className="text-slate-400">Spread</span>
                      <span className="text-yellow-400">{data.spread.toFixed(3)}%</span>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Order Book */}
          <div className="lg:col-span-3 bg-slate-800/80 backdrop-blur-xl rounded-2xl p-6 border border-slate-700/50">
            <h2 className="text-xl font-bold text-white mb-4 flex items-center gap-2">
              <BarChart3 className="w-5 h-5 text-blue-400" />
              دفتر سفارشات BTC/USDT
            </h2>
            
            <div className="space-y-4">
              {/* Asks */}
              <div>
                <h3 className="text-sm font-bold text-red-400 mb-2">فروش (Asks)</h3>
                <div className="space-y-1">
                  {orderBook.asks.slice().reverse().map((ask, index) => (
                    <div key={`ask-${index}`} className="flex justify-between items-center text-sm relative">
                      <div 
                        className="absolute inset-0 bg-red-500/10 rounded"
                        style={{ width: `${(ask.size / 5) * 100}%` }}
                      ></div>
                      <span className="text-red-400 font-mono relative z-10">{ask.price.toFixed(2)}</span>
                      <span className="text-slate-300 font-mono relative z-10">{ask.size.toFixed(4)}</span>
                      <span className="text-slate-400 text-xs font-mono relative z-10">{ask.total.toFixed(4)}</span>
                    </div>
                  ))}
                </div>
              </div>

              {/* Current Price */}
              <div className="py-2 px-3 bg-slate-700 rounded-lg text-center">
                <div className="text-lg font-bold text-white">
                  {formatPrice(marketData['BTCUSDT']?.price || 43847.82)}
                </div>
                <div className="text-xs text-slate-400">
                  Spread: {((marketData['BTCUSDT']?.ask - marketData['BTCUSDT']?.bid) || 2.7).toFixed(2)}
                </div>
              </div>

              {/* Bids */}
              <div>
                <h3 className="text-sm font-bold text-green-400 mb-2">خرید (Bids)</h3>
                <div className="space-y-1">
                  {orderBook.bids.map((bid, index) => (
                    <div key={`bid-${index}`} className="flex justify-between items-center text-sm relative">
                      <div 
                        className="absolute inset-0 bg-green-500/10 rounded"
                        style={{ width: `${(bid.size / 5) * 100}%` }}
                      ></div>
                      <span className="text-green-400 font-mono relative z-10">{bid.price.toFixed(2)}</span>
                      <span className="text-slate-300 font-mono relative z-10">{bid.size.toFixed(4)}</span>
                      <span className="text-slate-400 text-xs font-mono relative z-10">{bid.total.toFixed(4)}</span>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          </div>

          {/* Price Chart */}
          <div className="lg:col-span-6 bg-slate-800/80 backdrop-blur-xl rounded-2xl p-6 border border-slate-700/50">
            <div className="flex justify-between items-center mb-4">
              <h2 className="text-xl font-bold text-white">📈 نمودار قیمت BTC/USDT</h2>
              <div className="flex items-center gap-2">
                <select className="bg-slate-700 border border-slate-600 rounded px-3 py-1 text-white text-sm">
                  <option>1m</option>
                  <option>5m</option>
                  <option>15m</option>
                  <option>1h</option>
                  <option>4h</option>
                  <option>1d</option>
                </select>
                <div className="flex items-center gap-1 text-xs">
                  <div className={`w-2 h-2 rounded-full ${apiStatus === 'connected' ? 'bg-green-400' : 'bg-red-400'}`}></div>
                  <span className="text-slate-400">Live</span>
                </div>
              </div>
            </div>
            
            {/* Trading View Style Chart */}
            <div className="h-96 bg-slate-900/50 rounded-lg p-4">
              <div className="h-full flex items-center justify-center">
                <div className="text-center">
                  <div className="text-6xl mb-4">📊</div>
                  <div className="text-white text-lg font-bold">TradingView Chart</div>
                  <div className="text-slate-400 text-sm">
                    در نسخه واقعی، نمودار کندل استیک TradingView اینجا قرار می‌گیرد
                  </div>
                  <div className="mt-4 grid grid-cols-4 gap-4 text-sm">
                    <div className="bg-slate-800 p-2 rounded">
                      <div className="text-slate-400">Open</div>
                      <div className="text-white font-bold">{formatPrice(43200.45)}</div>
                    </div>
                    <div className="bg-slate-800 p-2 rounded">
                      <div className="text-slate-400">High</div>
                      <div className="text-green-400 font-bold">{formatPrice(44250.00)}</div>
                    </div>
                    <div className="bg-slate-800 p-2 rounded">
                      <div className="text-slate-400">Low</div>
                      <div className="text-red-400 font-bold">{formatPrice(42800.00)}</div>
                    </div>
                    <div className="bg-slate-800 p-2 rounded">
                      <div className="text-slate-400">Close</div>
                      <div className="text-white font-bold">{formatPrice(marketData['BTCUSDT']?.price || 43847.82)}</div>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        {/* Positions & Technical Analysis */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-6">
          
          {/* Active Positions */}
          <div className="bg-slate-800/80 backdrop-blur-xl rounded-2xl p-6 border border-slate-700/50">
            <div className="flex justify-between items-center mb-4">
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Target className="w-5 h-5 text-purple-400" />
                پوزیشن‌های فعال
              </h2>
              <div className="flex items-center gap-2">
                <button className="bg-green-600 hover:bg-green-700 text-white px-4 py-2 rounded-lg text-sm font-bold">
                  + Long
                </button>
                <button className="bg-red-600 hover:bg-red-700 text-white px-4 py-2 rounded-lg text-sm font-bold">
                  - Short
                </button>
              </div>
            </div>
            
            <div className="space-y-3">
              {activePositions.length === 0 ? (
                <div className="text-center py-8">
                  <div className="text-4xl mb-2">💼</div>
                  <div className="text-slate-400">هیچ پوزیشن فعالی وجود ندارد</div>
                </div>
              ) : (
                activePositions.map(position => (
                  <div key={position.id} className="bg-slate-700/50 rounded-lg p-4 border border-slate-600">
                    <div className="flex justify-between items-start mb-3">
                      <div className="flex items-center gap-3">
                        <div className={`w-3 h-3 rounded-full ${
                          position.side === 'LONG' ? 'bg-green-400' : 'bg-red-400'
                        }`}></div>
                        <div>
                          <div className="text-white font-bold">{position.symbol.replace('USDT', '/USDT')}</div>
                          <div className={`text-sm font-bold ${
                            position.side === 'LONG' ? 'text-green-400' : 'text-red-400'
                          }`}>
                            {position.side} {position.leverage}x
                          </div>
                        </div>
                      </div>
                      <button 
                        onClick={() => closePosition(position.id)}
                        className="bg-red-600 hover:bg-red-700 text-white px-3 py-1 rounded text-xs font-bold"
                      >
                        بستن
                      </button>
                    </div>
                    
                    <div className="grid grid-cols-2 gap-3 text-sm mb-3">
                      <div>
                        <span className="text-slate-400">سایز: </span>
                        <span className="text-white font-bold">{formatCrypto(position.size)}</span>
                      </div>
                      <div>
                        <span className="text-slate-400">قیمت ورود: </span>
                        <span className="text-white font-bold">{formatPrice(position.entryPrice)}</span>
                      </div>
                      <div>
                        <span className="text-slate-400">قیمت فعلی: </span>
                        <span className="text-cyan-400 font-bold">{formatPrice(position.currentPrice)}</span>
                      </div>
                      <div>
                        <span className="text-slate-400">مارژین: </span>
                        <span className="text-yellow-400 font-bold">{formatPrice(position.margin)}</span>
                      </div>
                    </div>
                    
                    <div className="flex justify-between items-center pt-3 border-t border-slate-600">
                      <div>
                        <div className="text-slate-400 text-xs">P&L غیرمحقق</div>
                        <div className={`font-bold ${
                          position.unrealizedPnl >= 0 ? 'text-green-400' : 'text-red-400'
                        }`}>
                          {formatPrice(position.unrealizedPnl)}
                        </div>
                      </div>
                      <div>
                        <div className="text-slate-400 text-xs">ROI</div>
                        <div className={`font-bold ${
                          position.roi >= 0 ? 'text-green-400' : 'text-red-400'
                        }`}>
                          {position.roi >= 0 ? '+' : ''}{position.roi}%
                        </div>
                      </div>
                      <div>
                        <div className="text-slate-400 text-xs">مدت زمان</div>
                        <div className="text-white font-bold">{position.duration}</div>
                      </div>
                    </div>
                    
                    <div className="mt-3 pt-3 border-t border-slate-600">
                      <div className="flex justify-between text-xs">
                        <span className="text-slate-400">تصفیه:</span>
                        <span className="text-red-400 font-bold">{formatPrice(position.liquidationPrice)}</span>
                      </div>
                    </div>
                  </div>
                ))
              )}
            </div>
          </div>

          {/* Technical Analysis */}
          <div className="bg-slate-800/80 backdrop-blur-xl rounded-2xl p-6 border border-slate-700/50">
            <h2 className="text-xl font-bold text-white mb-4 flex items-center gap-2">
              <Brain className="w-5 h-5 text-cyan-400" />
              تحلیل تکنیکال BTC/USDT
            </h2>
            
            <div className="space-y-4">
              {/* RSI */}
              <div className="bg-slate-700/50 rounded-lg p-3">
                <div className="flex justify-between items-center mb-2">
                  <span className="text-slate-300 text-sm">RSI (14)</span>
                  <span className={`font-bold ${
                    technicalData['BTCUSDT'].rsi.value > 70 ? 'text-red-400' :
                    technicalData['BTCUSDT'].rsi.value < 30 ? 'text-green-400' : 'text-yellow-400'
                  }`}>
                    {technicalData['BTCUSDT'].rsi.value.toFixed(1)}
                  </span>
                </div>
                <div className="bg-slate-600 rounded-full h-2">
                  <div 
                    className={`h-2 rounded-full ${
                      technicalData['BTCUSDT'].rsi.value > 70 ? 'bg-red-500' :
                      technicalData['BTCUSDT'].rsi.value < 30 ? 'bg-green-500' : 'bg-yellow-500'
                    }`}
                    style={{ width: `${technicalData['BTCUSDT'].rsi.value}%` }}
                  ></div>
                </div>
                <div className="flex justify-between text-xs text-slate-400 mt-1">
                  <span>Oversold (30)</span>
                  <span>Overbought (70)</span>
                </div>
              </div>

              {/* MACD */}
              <div className="bg-slate-700/50 rounded-lg p-3">
                <div className="flex justify-between items-center mb-2">
                  <span className="text-slate-300 text-sm">MACD</span>
                  <div className="text-right">
                    <div className={`font-bold text-sm ${
                      technicalData['BTCUSDT'].macd.macd > technicalData['BTCUSDT'].macd.signal ? 'text-green-400' : 'text-red-400'
                    }`}>
                      {technicalData['BTCUSDT'].macd.macd.toFixed(2)}
                    </div>
                    <div className="text-xs text-slate-400">
                      Signal: {technicalData['BTCUSDT'].macd.signal.toFixed(2)}
                    </div>
                  </div>
                </div>
                <div className="grid grid-cols-3 gap-2 text-xs">
                  <div className="text-center">
                    <div className="text-slate-400">MACD</div>
                    <div className={`font-bold ${technicalData['BTCUSDT'].macd.macd > 0 ? 'text-green-400' : 'text-red-400'}`}>
                      {technicalData['BTCUSDT'].macd.macd.toFixed(2)}
                    </div>
                  </div>
                  <div className="text-center">
                    <div className="text-slate-400">Signal</div>
                    <div className="text-blue-400 font-bold">
                      {technicalData['BTCUSDT'].macd.signal.toFixed(2)}
                    </div>
                  </div>
                  <div className="text-center">
                    <div className="text-slate-400">Hist</div>
                    <div className={`font-bold ${technicalData['BTCUSDT'].macd.histogram > 0 ? 'text-green-400' : 'text-red-400'}`}>
                      {technicalData['BTCUSDT'].macd.histogram.toFixed(2)}
                    </div>
                  </div>
                </div>
              </div>

              {/* Bollinger Bands */}
              <div className="bg-slate-700/50 rounded-lg p-3">
                <div className="flex justify-between items-center mb-2">
                  <span className="text-slate-300 text-sm">Bollinger Bands</span>
                  <span className="text-purple-400 font-bold text-xs">
                    {technicalData['BTCUSDT'].bollinger.position}
                  </span>
                </div>
                <div className="grid grid-cols-3 gap-2 text-xs">
                  <div className="text-center">
                    <div className="text-slate-400">Upper</div>
                    <div className="text-red-400 font-bold">{formatPrice(technicalData['BTCUSDT'].bollinger.upper)}</div>
                  </div>
                  <div className="text-center">
                    <div className="text-slate-400">Middle</div>
                    <div className="text-yellow-400 font-bold">{formatPrice(technicalData['BTCUSDT'].bollinger.middle)}</div>
                  </div>
                  <div className="text-center">
                    <div className="text-slate-400">Lower</div>
                    <div className="text-green-400 font-bold">{formatPrice(technicalData['BTCUSDT'].bollinger.lower)}</div>
                  </div>
                </div>
              </div>

              {/* EMA */}
              <div className="bg-slate-700/50 rounded-lg p-3">
                <div className="flex justify-between items-center mb-2">
                  <span className="text-slate-300 text-sm">EMA Trend</span>
                  <span className={`font-bold text-xs px-2 py-1 rounded ${
                    technicalData['BTCUSDT'].ema.trend === 'BULLISH' ? 'bg-green-600/20 text-green-400' : 'bg-red-600/20 text-red-400'
                  }`}>
                    {technicalData['BTCUSDT'].ema.trend}
                  </span>
                </div>
                <div className="grid grid-cols-3 gap-2 text-xs">
                  <div className="text-center">
                    <div className="text-slate-400">EMA20</div>
                    <div className="text-cyan-400 font-bold">{formatPrice(technicalData['BTCUSDT'].ema.ema20)}</div>
                  </div>
                  <div className="text-center">
                    <div className="text-slate-400">EMA50</div>
                    <div className="text-purple-400 font-bold">{formatPrice(technicalData['BTCUSDT'].ema.ema50)}</div>
                  </div>
                  <div className="text-center">
                    <div className="text-slate-400">EMA200</div>
                    <div className="text-orange-400 font-bold">{formatPrice(technicalData['BTCUSDT'].ema.ema200)}</div>
                  </div>
                </div>
              </div>

              {/* Volume Analysis */}
              <div className="bg-slate-700/50 rounded-lg p-3">
                <div className="flex justify-between items-center mb-2">
                  <span className="text-slate-300 text-sm">Volume Analysis</span>
                  <span className={`font-bold text-xs px-2 py-1 rounded ${
                    technicalData['BTCUSDT'].volume.signal === 'STRONG' ? 'bg-green-600/20 text-green-400' : 'bg-yellow-600/20 text-yellow-400'
                  }`}>
                    {technicalData['BTCUSDT'].volume.signal}
                  </span>
                </div>
                <div className="flex justify-between text-xs">
                  <div>
                    <div className="text-slate-400">Current</div>
                    <div className="text-white font-bold">{(technicalData['BTCUSDT'].volume.current / 1e9).toFixed(2)}B</div>
                  </div>
                  <div>
                    <div className="text-slate-400">Avg 20</div>
                    <div className="text-slate-300 font-bold">{(technicalData['BTCUSDT'].volume.avg20 / 1e9).toFixed(2)}B</div>
                  </div>
                  <div>
                    <div className="text-slate-400">Ratio</div>
                    <div className={`font-bold ${technicalData['BTCUSDT'].volume.ratio > 1 ? 'text-green-400' : 'text-red-400'}`}>
                      {technicalData['BTCUSDT'].volume.ratio.toFixed(2)}x
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        {/* Trade History & Risk Management */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 mb-6">
          
          {/* Recent Trades */}
          <div className="lg:col-span-2 bg-slate-800/80 backdrop-blur-xl rounded-2xl p-6 border border-slate-700/50">
            <h2 className="text-xl font-bold text-white mb-4 flex items-center gap-2">
              <Activity className="w-5 h-5 text-green-400" />
              تاریخچه معاملات اخیر
            </h2>
            
            <div className="space-y-3 max-h-96 overflow-y-auto">
              {tradeHistory.length === 0 ? (
                <div className="text-center py-8">
                  <div className="text-4xl mb-2">📊</div>
                  <div className="text-slate-400">هنوز معامله‌ای انجام نشده</div>
                </div>
              ) : (
                tradeHistory.map(trade => (
                  <div key={trade.id} className="bg-slate-700/50 rounded-lg p-4 border border-slate-600">
                    <div className="flex justify-between items-start mb-3">
                      <div className="flex items-center gap-3">
                        <div className={`w-3 h-3 rounded-full ${
                          trade.side === 'BUY' || trade.side === 'LONG' ? 'bg-green-400' : 'bg-red-400'
                        }`}></div>
                        <div>
                          <div className="text-white font-bold">{trade.symbol.replace('USDT', '/USDT')}</div>
                          <div className={`text-sm font-bold ${
                            trade.side === 'BUY' || trade.side === 'LONG' ? 'text-green-400' : 'text-red-400'
                          }`}>
                            {trade.side}
                          </div>
                        </div>
                      </div>
                      <div className="text-right">
                        <div className={`font-bold ${trade.netPnl >= 0 ? 'text-green-400' : 'text-red-400'}`}>
                          {trade.netPnl >= 0 ? '+' : ''}{formatPrice(trade.netPnl)}
                        </div>
                        <div className="text-slate-400 text-xs">
                          {new Date(trade.timestamp).toLocaleTimeString('fa-IR')}
                        </div>
                      </div>
                    </div>
                    
                    <div className="grid grid-cols-4 gap-3 text-sm mb-3">
                      <div>
                        <span className="text-slate-400 text-xs">سایز</span>
                        <div className="text-white font-bold">{formatCrypto(trade.size)}</div>
                      </div>
                      <div>
                        <span className="text-slate-400 text-xs">ورود</span>
                        <div className="text-cyan-400 font-bold">{formatPrice(trade.entryPrice)}</div>
                      </div>
                      <div>
                        <span className="text-slate-400 text-xs">خروج</span>
                        <div className="text-purple-400 font-bold">{formatPrice(trade.exitPrice)}</div>
                      </div>
                      <div>
                        <span className="text-slate-400 text-xs">مدت</span>
                        <div className="text-white font-bold">{trade.duration}</div>
                      </div>
                    </div>
                    
                    <div className="flex justify-between items-center pt-3 border-t border-slate-600 text-xs">
                      <span className="text-slate-400">{trade.strategy}</span>
                      <span className="text-slate-400">{trade.reason}</span>
                      <span className="text-yellow-400">کارمزد: {formatPrice(trade.fee)}</span>
                    </div>
                  </div>
                ))
              )}
            </div>
          </div>

          {/* Risk Management */}
          <div className="bg-slate-800/80 backdrop-blur-xl rounded-2xl p-6 border border-slate-700/50">
            <h2 className="text-xl font-bold text-white mb-4 flex items-center gap-2">
              <Shield className="w-5 h-5 text-red-400" />
              مدیریت ریسک
            </h2>
            
            <div className="space-y-4">
              <div className="bg-slate-700/50 rounded-lg p-3">
                <div className="flex justify-between items-center mb-2">
                  <span className="text-slate-300 text-sm">حداکثر اندازه پوزیشن</span>
                  <span className="text-white font-bold">{formatPrice(riskSettings.maxPositionSize)}</span>
                </div>
              </div>
              
              <div className="bg-slate-700/50 rounded-lg p-3">
                <div className="flex justify-between items-center mb-2">
                  <span className="text-slate-300 text-sm">حداکثر اهرم</span>
                  <span className="text-yellow-400 font-bold">{riskSettings.maxLeverage}x</span>
                </div>
              </div>
              
              <div className="bg-slate-700/50 rounded-lg p-3">
                <div className="flex justify-between items-center mb-2">
                  <span className="text-slate-300 text-sm">درصد حد ضرر</span>
                  <span className="text-red-400 font-bold">{riskSettings.stopLossPercent}%</span>
                </div>
              </div>
              
              <div className="bg-slate-700/50 rounded-lg p-3">
                <div className="flex justify-between items-center mb-2">
                  <span className="text-slate-300 text-sm">درصد حد سود</span>
                  <span className="text-green-400 font-bold">{riskSettings.takeProfitPercent}%</span>
                </div>
              </div>
              
              <div className="bg-slate-700/50 rounded-lg p-3">
                <div className="flex justify-between items-center mb-2">
                  <span className="text-slate-300 text-sm">حداکثر ضرر روزانه</span>
                  <span className="text-red-400 font-bold">{formatPrice(riskSettings.maxDailyLoss)}</span>
                </div>
                <div className="mt-2">
                  <div className="bg-slate-600 rounded-full h-2">
                    <div 
                      className="bg-red-500 h-2 rounded-full"
                      style={{ width: `${Math.abs(balance.dailyPnl) / riskSettings.maxDailyLoss * 100}%` }}
                    ></div>
                  </div>
                  <div className="flex justify-between text-xs text-slate-400 mt-1">
                    <span>امروز: {formatPrice(balance.dailyPnl)}</span>
                    <span>{((Math.abs(balance.dailyPnl) / riskSettings.maxDailyLoss) * 100).toFixed(1)}%</span>
                  </div>
                </div>
              </div>
              
              <div className="bg-slate-700/50 rounded-lg p-3">
                <div className="flex justify-between items-center mb-2">
                  <span className="text-slate-300 text-sm">ریسک هر معامله</span>
                  <span className="text-yellow-400 font-bold">{riskSettings.riskPerTrade}%</span>
                </div>
              </div>
              
              <div className="bg-slate-700/50 rounded-lg p-3">
                <div className="flex justify-between items-center mb-2">
                  <span className="text-slate-300 text-sm">حداکثر درو داون</span>
                  <span className="text-red-400 font-bold">{riskSettings.maxDrawdown}%</span>
                </div>
                <div className="mt-2">
                  <div className="bg-slate-600 rounded-full h-2">
                    <div 
                      className="bg-red-500 h-2 rounded-full"
                      style={{ width: `${(tradingMetrics.currentDrawdown / riskSettings.maxDrawdown) * 100}%` }}
                    ></div>
                  </div>
                  <div className="flex justify-between text-xs text-slate-400 mt-1">
                    <span>فعلی: {tradingMetrics.currentDrawdown}%</span>
                    <span>{((tradingMetrics.currentDrawdown / riskSettings.maxDrawdown) * 100).toFixed(1)}%</span>
                  </div>
                </div>
              </div>

              {/* Risk Alerts */}
              <div className="space-y-2">
                {balance.dailyPnl < -riskSettings.maxDailyLoss * 0.8 && (
                  <div className="bg-red-900/30 border border-red-600/50 rounded-lg p-3">
                    <div className="flex items-center gap-2">
                      <AlertTriangle className="w-4 h-4 text-red-400" />
                      <span className="text-red-400 text-sm font-bold">هشدار ضرر روزانه</span>
                    </div>
                    <div className="text-red-300 text-xs mt-1">
                      نزدیک به حد ضرر روزانه هستید
                    </div>
                  </div>
                )}
                
                {tradingMetrics.currentDrawdown > riskSettings.maxDrawdown * 0.7 && (
                  <div className="bg-yellow-900/30 border border-yellow-600/50 rounded-lg p-3">
                    <div className="flex items-center gap-2">
                      <AlertTriangle className="w-4 h-4 text-yellow-400" />
                      <span className="text-yellow-400 text-sm font-bold">هشدار درو داون</span>
                    </div>
                    <div className="text-yellow-300 text-xs mt-1">
                      درو داون بالا - کاهش ریسک توصیه می‌شود
                    </div>
                  </div>
                )}
              </div>
            </div>
          </div>
        </div>

        {/* Market Microstructure & Advanced Settings */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-6">
          
          {/* Market Microstructure */}
          <div className="bg-slate-800/80 backdrop-blur-xl rounded-2xl p-6 border border-slate-700/50">
            <h2 className="text-xl font-bold text-white mb-4 flex items-center gap-2">
              <Eye className="w-5 h-5 text-cyan-400" />
              ریزساختار بازار
            </h2>
            
            <div className="space-y-4">
              {/* Order Flow */}
              <div className="bg-slate-700/50 rounded-lg p-4">
                <div className="flex justify-between items-center mb-3">
                  <span className="text-slate-300 font-bold">جریان سفارشات</span>
                  <span className={`px-2 py-1 rounded text-xs font-bold ${
                    microstructure.orderFlow.aggression === 'MODERATE_BUY' ? 'bg-green-600/20 text-green-400' :
                    microstructure.orderFlow.aggression === 'MODERATE_SELL' ? 'bg-red-600/20 text-red-400' :
                    'bg-gray-600/20 text-gray-400'
                  }`}>
                    {microstructure.orderFlow.aggression}
                  </span>
                </div>
                
                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <div className="text-green-400 text-sm font-bold mb-1">حجم خرید</div>
                    <div className="text-white font-bold">{(microstructure.orderFlow.buyVolume / 1e6).toFixed(1)}M</div>
                    <div className="bg-slate-600 rounded-full h-1 mt-1">
                      <div 
                        className="bg-green-500 h-1 rounded-full"
                        style={{ width: `${(microstructure.orderFlow.buyVolume / (microstructure.orderFlow.buyVolume + microstructure.orderFlow.sellVolume)) * 100}%` }}
                      ></div>
                    </div>
                  </div>
                  <div>
                    <div className="text-red-400 text-sm font-bold mb-1">حجم فروش</div>
                    <div className="text-white font-bold">{(microstructure.orderFlow.sellVolume / 1e6).toFixed(1)}M</div>
                    <div className="bg-slate-600 rounded-full h-1 mt-1">
                      <div 
                        className="bg-red-500 h-1 rounded-full"
                        style={{ width: `${(microstructure.orderFlow.sellVolume / (microstructure.orderFlow.buyVolume + microstructure.orderFlow.sellVolume)) * 100}%` }}
                      ></div>
                    </div>
                  </div>
                </div>
                
                <div className="mt-3 pt-3 border-t border-slate-600">
                  <div className="flex justify-between text-sm">
                    <span className="text-slate-400">نسبت خرید/فروش:</span>
                    <span className={`font-bold ${microstructure.orderFlow.ratio > 1 ? 'text-green-400' : 'text-red-400'}`}>
                      {microstructure.orderFlow.ratio.toFixed(2)}
                    </span>
                  </div>
                </div>
              </div>

              {/* Liquidations */}
              <div className="bg-slate-700/50 rounded-lg p-4">
                <div className="flex justify-between items-center mb-3">
                  <span className="text-slate-300 font-bold">تصفیه‌ها</span>
                  <span className={`px-2 py-1 rounded text-xs font-bold ${
                    microstructure.liquidations.pressure === 'LONG_SQUEEZE' ? 'bg-red-600/20 text-red-400' :
                    microstructure.liquidations.pressure === 'SHORT_SQUEEZE' ? 'bg-green-600/20 text-green-400' :
                    'bg-gray-600/20 text-gray-400'
                  }`}>
                    {microstructure.liquidations.pressure}
                  </span>
                </div>
                
                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <div className="text-red-400 text-sm font-bold mb-1">Long تصفیه</div>
                    <div className="text-white font-bold">{formatPrice(microstructure.liquidations.longLiqs)}</div>
                  </div>
                  <div>
                    <div className="text-green-400 text-sm font-bold mb-1">Short تصفیه</div>
                    <div className="text-white font-bold">{formatPrice(microstructure.liquidations.shortLiqs)}</div>
                  </div>
                </div>
              </div>

              {/* Funding Rate */}
              <div className="bg-slate-700/50 rounded-lg p-4">
                <div className="flex justify-between items-center mb-2">
                  <span className="text-slate-300 font-bold">نرخ تأمین مالی</span>
                  <span className={`font-bold ${microstructure.fundingRate > 0 ? 'text-red-400' : 'text-green-400'}`}>
                    {(microstructure.fundingRate * 100).toFixed(4)}%
                  </span>
                </div>
                <div className="text-slate-400 text-xs">
                  {microstructure.fundingRate > 0 ? 'Long پرداخت می‌کنند' : 'Short پرداخت می‌کنند'}
                </div>
              </div>

              {/* Open Interest */}
              <div className="bg-slate-700/50 rounded-lg p-4">
                <div className="flex justify-between items-center mb-2">
                  <span className="text-slate-300 font-bold">بهره باز</span>
                  <span className="text-cyan-400 font-bold">{formatPrice(microstructure.openInterest)}</span>
                </div>
                <div className="flex justify-between text-xs">
                  <span className="text-slate-400">تغییر 24ساعته:</span>
                  <span className={`font-bold ${microstructure.oiChange24h > 0 ? 'text-green-400' : 'text-red-400'}`}>
                    {microstructure.oiChange24h > 0 ? '+' : ''}{microstructure.oiChange24h.toFixed(2)}%
                  </span>
                </div>
              </div>

              {/* Options Flow */}
              <div className="bg-slate-700/50 rounded-lg p-4">
                <div className="flex justify-between items-center mb-3">
                  <span className="text-slate-300 font-bold">جریان اختیارات</span>
                </div>
                
                <div className="space-y-2 text-xs">
                  <div className="flex justify-between">
                    <span className="text-slate-400">Call/Put Ratio:</span>
                    <span className="text-purple-400 font-bold">{microstructure.optionsFlow.callPutRatio.toFixed(2)}</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-slate-400">Implied Vol:</span>
                    <span className="text-yellow-400 font-bold">{(microstructure.optionsFlow.impliedVol * 100).toFixed(1)}%</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-slate-400">Gamma:</span>
                    <span className="text-orange-400 font-bold">{microstructure.optionsFlow.gamma.toFixed(4)}</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-slate-400">Skew:</span>
                    <span className={`font-bold ${microstructure.optionsFlow.skew > 0 ? 'text-green-400' : 'text-red-400'}`}>
                      {microstructure.optionsFlow.skew.toFixed(2)}
                    </span>
                  </div>
                </div>
              </div>
            </div>
          </div>

          {/* Advanced Bot Settings */}
          <div className="bg-slate-800/80 backdrop-blur-xl rounded-2xl p-6 border border-slate-700/50">
            <h2 className="text-xl font-bold text-white mb-4 flex items-center gap-2">
              <Settings className="w-5 h-5 text-purple-400" />
              تنظیمات پیشرفته ربات
            </h2>
            
            <div className="space-y-4">
              
              {/* Strategy Selection */}
              <div className="bg-slate-700/50 rounded-lg p-4">
                <label className="text-slate-300 text-sm font-bold mb-2 block">استراتژی اصلی</label>
                <select 
                  value={strategyConfig.primary}
                  onChange={(e) => setStrategyConfig(prev => ({...prev, primary: e.target.value}))}
                  className="w-full bg-slate-600 border border-slate-500 rounded-lg px-3 py-2 text-white text-sm"
                >
                  <option value="MULTI_TIMEFRAME_MOMENTUM">Multi-Timeframe Momentum</option>
                  <option value="MEAN_REVERSION">Mean Reversion</option>
                  <option value="BREAKOUT_SCALPING">Breakout Scalping</option>
                  <option value="GRID_TRADING">Grid Trading</option>
                  <option value="DCA_STRATEGY">DCA Strategy</option>
                  <option value="ARBITRAGE">Arbitrage</option>
                </select>
              </div>

              {/* Timeframes */}
              <div className="bg-slate-700/50 rounded-lg p-4">
                <label className="text-slate-300 text-sm font-bold mb-3 block">بازه‌های زمانی فعال</label>
                <div className="grid grid-cols-3 gap-2">
                  {['1m', '5m', '15m', '1h', '4h', '1d'].map(tf => (
                    <label key={tf} className="flex items-center gap-2 cursor-pointer">
                      <input 
                        type="checkbox" 
                        checked={strategyConfig.timeframes.includes(tf)}
                        onChange={(e) => {
                          if (e.target.checked) {
                            setStrategyConfig(prev => ({
                              ...prev, 
                              timeframes: [...prev.timeframes, tf]
                            }));
                          } else {
                            setStrategyConfig(prev => ({
                              ...prev,
                              timeframes: prev.timeframes.filter(t => t !== tf)
                            }));
                          }
                        }}
                        className="rounded border-slate-500 bg-slate-600 text-blue-500"
                      />
                      <span className="text-slate-300 text-xs">{tf}</span>
                    </label>
                  ))}
                </div>
              </div>

              {/* Risk Settings */}
              <div className="space-y-3">
                <div className="bg-slate-700/50 rounded-lg p-3">
                  <label className="text-slate-300 text-sm font-bold mb-2 block">
                    حداکثر اندازه پوزیشن: {formatPrice(riskSettings.maxPositionSize)}
                  </label>
                  <input 
                    type="range"
                    min="1000"
                    max="50000"
                    step="1000"
                    value={riskSettings.maxPositionSize}
                    onChange={(e) => setRiskSettings(prev => ({...prev, maxPositionSize: Number(e.target.value)}))}
                    className="w-full"
                  />
                </div>

                <div className="bg-slate-700/50 rounded-lg p-3">
                  <label className="text-slate-300 text-sm font-bold mb-2 block">
                    حداکثر اهرم: {riskSettings.maxLeverage}x
                  </label>
                  <input 
                    type="range"
                    min="1"
                    max="10"
                    step="1"
                    value={riskSettings.maxLeverage}
                    onChange={(e) => setRiskSettings(prev => ({...prev, maxLeverage: Number(e.target.value)}))}
                    className="w-full"
                  />
                </div>

                <div className="bg-slate-700/50 rounded-lg p-3">
                  <label className="text-slate-300 text-sm font-bold mb-2 block">
                    درصد حد ضرر: {riskSettings.stopLossPercent}%
                  </label>
                  <input 
                    type="range"
                    min="0.5"
                    max="10"
                    step="0.1"
                    value={riskSettings.stopLossPercent}
                    onChange={(e) => setRiskSettings(prev => ({...prev, stopLossPercent: Number(e.target.value)}))}
                    className="w-full"
                  />
                </div>

                <div className="bg-slate-700/50 rounded-lg p-3">
                  <label className="text-slate-300 text-sm font-bold mb-2 block">
                    درصد حد سود: {riskSettings.takeProfitPercent}%
                  </label>
                  <input 
                    type="range"
                    min="1"
                    max="20"
                    step="0.1"
                    value={riskSettings.takeProfitPercent}
                    onChange={(e) => setRiskSettings(prev => ({...prev, takeProfitPercent: Number(e.target.value)}))}
                    className="w-full"
                  />
                </div>

                <div className="bg-slate-700/50 rounded-lg p-3">
                  <label className="text-slate-300 text-sm font-bold mb-2 block">
                    ریسک هر معامله: {riskSettings.riskPerTrade}%
                  </label>
                  <input 
                    type="range"
                    min="0.5"
                    max="5"
                    step="0.1"
                    value={riskSettings.riskPerTrade}
                    onChange={(e) => setRiskSettings(prev => ({...prev, riskPerTrade: Number(e.target.value)}))}
                    className="w-full"
                  />
                </div>
              </div>

              {/* Indicator Settings */}
              <div className="bg-slate-700/50 rounded-lg p-4">
                <label className="text-slate-300 text-sm font-bold mb-3 block">تنظیمات اندیکاتورها</label>
                
                <div className="space-y-3">
                  <div className="flex items-center justify-between">
                    <span className="text-slate-300 text-xs">RSI</span>
                    <label className="flex items-center gap-2">
                      <input 
                        type="checkbox"
                        checked={strategyConfig.indicators.rsi.enabled}
                        onChange={(e) => setStrategyConfig(prev => ({
                          ...prev,
                          indicators: {
                            ...prev.indicators,
                            rsi: { ...prev.indicators.rsi, enabled: e.target.checked }
                          }
                        }))}
                        className="rounded border-slate-500 bg-slate-600 text-blue-500"
                      />
                      <span className="text-xs text-slate-400">فعال</span>
                    </label>
                  </div>
                  
                  <div className="flex items-center justify-between">
                    <span className="text-slate-300 text-xs">MACD</span>
                    <label className="flex items-center gap-2">
                      <input 
                        type="checkbox"
                        checked={strategyConfig.indicators.macd.enabled}
                        onChange={(e) => setStrategyConfig(prev => ({
                          ...prev,
                          indicators: {
                            ...prev.indicators,
                            macd: { ...prev.indicators.macd, enabled: e.target.checked }
                          }
                        }))}
                        className="rounded border-slate-500 bg-slate-600 text-blue-500"
                      />
                      <span className="text-xs text-slate-400">فعال</span>
                    </label>
                  </div>
                  
                  <div className="flex items-center justify-between">
                    <span className="text-slate-300 text-xs">Bollinger Bands</span>
                    <label className="flex items-center gap-2">
                      <input 
                        type="checkbox"
                        checked={strategyConfig.indicators.bollinger.enabled}
                        onChange={(e) => setStrategyConfig(prev => ({
                          ...prev,
                          indicators: {
                            ...prev.indicators,
                            bollinger: { ...prev.indicators.bollinger, enabled: e.target.checked }
                          }
                        }))}
                        className="rounded border-slate-500 bg-slate-600 text-blue-500"
                      />
                      <span className="text-xs text-slate-400">فعال</span>
                    </label>
                  </div>
                  
                  <div className="flex items-center justify-between">
                    <span className="text-slate-300 text-xs">EMA</span>
                    <label className="flex items-center gap-2">
                      <input 
                        type="checkbox"
                        checked={strategyConfig.indicators.ema.enabled}
                        onChange={(e) => setStrategyConfig(prev => ({
                          ...prev,
                          indicators: {
                            ...prev.indicators,
                            ema: { ...prev.indicators.ema, enabled: e.target.checked }
                          }
                        }))}
                        className="rounded border-slate-500 bg-slate-600 text-blue-500"
                      />
                      <span className="text-xs text-slate-400">فعال</span>
                    </label>
                  </div>

                  <div className="flex items-center justify-between">
                    <span className="text-slate-300 text-xs">Volume Analysis</span>
                    <label className="flex items-center gap-2">
                      <input 
                        type="checkbox"
                        checked={strategyConfig.indicators.volume.enabled}
                        onChange={(e) => setStrategyConfig(prev => ({
                          ...prev,
                          indicators: {
                            ...prev.indicators,
                            volume: { ...prev.indicators.volume, enabled: e.target.checked }
                          }
                        }))}
                        className="rounded border-slate-500 bg-slate-600 text-blue-500"
                      />
                      <span className="text-xs text-slate-400">فعال</span>
                    </label>
                  </div>
                </div>
              </div>

              {/* Quick Actions */}
              <div className="grid grid-cols-2 gap-3">
                <button 
                  onClick={() => {
                    // Reset all settings to default
                    setRiskSettings({
                      maxPositionSize: 10000,
                      maxLeverage: 5,
                      stopLossPercent: 2.5,
                      takeProfitPercent: 5.0,
                      maxDailyLoss: 1000,
                      maxDrawdown: 15,
                      riskPerTrade: 2,
                      correlationLimit: 0.7,
                      volatilityLimit: 80,
                      liquidationBuffer: 20
                    });
                  }}
                  className="bg-yellow-600 hover:bg-yellow-700 text-white px-4 py-2 rounded-lg text-sm font-bold"
                >
                  ریست تنظیمات
                </button>
                <button 
                  onClick={() => {
                    // Save settings to localStorage (in real app)
                    alert('تنظیمات ذخیره شد');
                  }}
                  className="bg-blue-600 hover:bg-blue-700 text-white px-4 py-2 rounded-lg text-sm font-bold"
                >
                  ذخیره تنظیمات
                </button>
              </div>
            </div>
          </div>
        </div>

        {/* Footer Warning */}
        <div className="bg-gradient-to-r from-red-900/30 via-orange-900/30 to-yellow-900/30 border border-red-500/40 rounded-2xl p-6">
          <div className="flex items-center gap-3 mb-4">
            <AlertTriangle className="w-8 h-8 text-red-400" />
            <h3 className="font-bold text-red-400 text-xl">⚠️ هشدارهای بحرانی سیستم حرفه‌ای</h3>
          </div>
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6 text-sm">
            <div className="space-y-3">
              <h4 className="text-yellow-400 font-bold">🔥 ریسک‌های مالی</h4>
              <ul className="space-y-1 text-yellow-200">
                <li>• این سیستم قابلیت اتصال به API واقعی صرافی‌ها را دارد</li>
                <li>• معاملات با پول واقعی بسیار پرخطر است</li>
                <li>• ممکن است تمام سرمایه خود را از دست دهید</li>
                <li>• هرگز پول ضروری زندگی را ریسک نکنید</li>
              </ul>
            </div>
            
            <div className="space-y-3">
              <h4 className="text-orange-400 font-bold">⚡ ریسک‌های تکنیکال</h4>
              <ul className="space-y-1 text-orange-200">
                <li>• قطع اینترنت ممکن است منجر به ضرر شود</li>
                <li>• خرابی سرور صرافی خطرناک است</li>
                <li>• Flash crash ها می‌توانند تصفیه ایجاد کنند</li>
                <li>• همیشه Stop Loss مناسب تنظیم کنید</li>
              </ul>
            </div>
            
            <div className="space-y-3">
              <h4 className="text-red-400 font-bold">🛡️ توصیه‌های ایمنی</h4>
              <ul className="space-y-1 text-red-200">
                <li>• حتماً در حالت Paper Trading تست کنید</li>
                <li>• با مبالغ کوچک شروع کنید</li>
                <li>• از مشاوران مالی کمک بگیرید</li>
                <li>• به هیچ عنوان تمام تخم‌مرغ‌ها را در یک سبد نگذارید</li>
              </ul>
            </div>
          </div>
          
          <div className="mt-6 p-4 bg-slate-900/50 rounded-lg border border-slate-600">
            <div className="text-center">
              <div className="text-slate-300 text-lg font-bold mb-2">
                🎯 این سیستم برای معامله‌گران حرفه‌ای طراحی شده است
              </div>
              <div className="text-slate-400 text-sm">
                لطفاً قبل از استفاده در بازار واقعی، حداقل 6 ماه تجربه در Paper Trading کسب کنید
              </div>
            </div>
          </div>
        </div>

      </div>
    </div>
  );
};

export default ProfessionalTradingBot;import React, { useState, useEffect, useRef } from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, AreaChart, Area, CandlestickChart, BarChart, Bar } from 'recharts';
import { TrendingUp, TrendingDown, DollarSign, Activity, Settings, AlertTriangle, Play, Pause, BarChart3, Brain, Zap, Shield, Target, Cpu, Eye, Globe, Award, Rocket, Layers, Wifi, Database, Clock, TrendingDown as Bearish } from 'lucide-react';

const ProfessionalTradingBot = () => {
  const [isConnected, setIsConnected] = useState(false);
  const [isActive, setIsActive] = useState(false);
  const [apiStatus, setApiStatus] = useState('disconnected');
  
  // Portfolio Management
  const [balance, setBalance] = useState({
    total: 50000,
    available: 47500,
    locked: 2500,
    pnl: 1250.50,
    dailyPnl: 325.75
  });

  // Real-time Market Data
  const [marketData, setMarketData] = useState({
    'BTCUSDT': { 
      price: 43847.82, 
      change24h: 2.34, 
      volume24h: 28453672000, 
      high24h: 44250.00, 
      low24h: 42800.00,
      bid: 43845.50,
      ask: 43848.20,
      spread: 0.006,
      lastUpdate: Date.now()
    },
    'ETHUSDT': { 
      price: 2658.45, 
      change24h: 3.12, 
      volume24h: 15234567000, 
      high24h: 2695.30, 
      low24h: 2580.10,
      bid: 2658.20,
      ask: 2658.70,
      spread: 0.019,
      lastUpdate: Date.now()
    },
    'BNBUSDT': { 
      price: 314.87, 
      change24h: -1.25, 
      volume24h: 1234567000, 
      high24h: 322.45, 
      low24h: 310.20,
      bid: 314.85,
      ask: 314.90,
      spread: 0.016,
      lastUpdate: Date.now()
    }
  });

  // Advanced Trading Metrics
  const [tradingMetrics, setTradingMetrics] = useState({
    totalTrades: 1247,
    winningTrades: 847,
    losingTrades: 400,
    winRate: 67.92,
    avgWin: 145.32,
    avgLoss: -89.75,
    profitFactor: 1.85,
    sharpeRatio: 2.14,
    maxDrawdown: 8.45,
    currentDrawdown: 2.31,
    totalPnl: 12547.83,
    dailyPnl: 425.67,
    weeklyPnl: 1247.89,
    monthlyPnl: 4523.45,
    accuracy: 89.3,
    avgHoldTime: '4h 23m',
    bestTrade: 1247.85,
    worstTrade: -523.92
  });

  // Live Order Book Data
  const [orderBook, setOrderBook] = useState({
    bids: [
      { price: 43845.50, size: 2.45, total: 2.45 },
      { price: 43844.20, size: 1.87, total: 4.32 },
      { price: 43843.10, size: 3.24, total: 7.56 },
      { price: 43842.05, size: 0.95, total: 8.51 },
      { price: 43841.30, size: 4.12, total: 12.63 }
    ],
    asks: [
      { price: 43848.20, size: 1.23, total: 1.23 },
      { price: 43849.15, size: 2.87, total: 4.10 },
      { price: 43850.45, size: 1.56, total: 5.66 },
      { price: 43851.80, size: 3.44, total: 9.10 },
      { price: 43852.90, size: 2.15, total: 11.25 }
    ]
  });

  // Active Positions
  const [activePositions, setActivePositions] = useState([
    {
      id: 'pos_001',
      symbol: 'BTCUSDT',
      side: 'LONG',
      size: 0.25,
      entryPrice: 43200.00,
      currentPrice: 43847.82,
      unrealizedPnl: 161.96,
      leverage: 3,
      margin: 3600.00,
      liquidationPrice: 41150.00,
      duration: '2h 45m',
      roi: 13.5
    },
    {
      id: 'pos_002',
      symbol: 'ETHUSDT',
      side: 'LONG',
      size: 2.5,
      entryPrice: 2580.00,
      currentPrice: 2658.45,
      unrealizedPnl: 196.13,
      leverage: 2,
      margin: 3225.00,
      liquidationPrice: 2320.00,
      duration: '5h 12m',
      roi: 6.1
    }
  ]);

  // Recent Trades History
  const [tradeHistory, setTradeHistory] = useState([
    {
      id: 'trade_001',
      symbol: 'BTCUSDT',
      side: 'SELL',
      size: 0.15,
      entryPrice: 42800.00,
      exitPrice: 43650.00,
      pnl: 127.50,
      fee: 12.75,
      netPnl: 114.75,
      duration: '3h 22m',
      timestamp: Date.now() - 1800000,
      strategy: 'Momentum Breakout',
      reason: 'Take Profit Hit'
    },
    {
      id: 'trade_002',
      symbol: 'ETHUSDT',
      side: 'BUY',
      size: 1.8,
      entryPrice: 2620.00,
      exitPrice: 2595.00,
      pnl: -45.00,
      fee: 9.43,
      netPnl: -54.43,
      duration: '1h 45m',
      timestamp: Date.now() - 3600000,
      strategy: 'Mean Reversion',
      reason: 'Stop Loss Hit'
    }
  ]);

  // Advanced Technical Indicators
  const [technicalData, setTechnicalData] = useState({
    'BTCUSDT': {
      rsi: { value: 58.42, signal: 'NEUTRAL', strength: 'MEDIUM' },
      macd: { 
        macd: 245.67, 
        signal: 267.89, 
        histogram: -22.22,
        trend: 'BEARISH',
        strength: 'WEAK'
      },
      bollinger: {
        upper: 44250.00,
        middle: 43500.00,
        lower: 42750.00,
        position: 'UPPER_BAND',
        squeeze: false
      },
      ema: {
        ema20: 43456.78,
        ema50: 42987.45,
        ema200: 41234.56,
        trend: 'BULLISH'
      },
      volume: {
        current: 28453672000,
        avg20: 25678934000,
        ratio: 1.11,
        signal: 'STRONG'
      },
      fibonacci: {
        level_236: 42456.78,
        level_382: 43123.45,
        level_500: 43567.89,
        level_618: 43987.23,
        resistance: 44234.56,
        support: 42789.34
      }
    }
  });

  // Market Microstructure Data
  const [microstructure, setMicrostructure] = useState({
    orderFlow: {
      buyVolume: 15234567,
      sellVolume: 13456789,
      ratio: 1.13,
      aggression: 'MODERATE_BUY'
    },
    liquidations: {
      longLiqs: 2345678,
      shortLiqs: 1876543,
      ratio: 1.25,
      pressure: 'LONG_SQUEEZE'
    },
    fundingRate: 0.0025,
    openInterest: 45672834567,
    oiChange24h: 2.34,
    optionsFlow: {
      callPutRatio: 1.45,
      impliedVol: 0.78,
      gamma: 0.0023,
      skew: -0.12
    }
  });

  // Risk Management Settings
  const [riskSettings, setRiskSettings] = useState({
    maxPositionSize: 10000, // USD
    maxLeverage: 5,
    stopLossPercent: 2.5,
    takeProfitPercent: 5.0,
    maxDailyLoss: 1000,
    maxDrawdown: 15,
    riskPerTrade: 2,
    correlationLimit: 0.7,
    volatilityLimit: 80,
    liquidationBuffer: 20 // %
  });

  // Strategy Configuration
  const [strategyConfig, setStrategyConfig] = useState({
    primary: 'MULTI_TIMEFRAME_MOMENTUM',
    secondary: 'MEAN_REVERSION',
    timeframes: ['1m', '5m', '15m', '1h', '4h'],
    indicators: {
      rsi: { enabled: true, period: 14, overbought: 70, oversold: 30 },
      macd: { enabled: true, fast: 12, slow: 26, signal: 9 },
      bollinger: { enabled: true, period: 20, deviation: 2 },
      ema: { enabled: true, periods: [20, 50, 200] },
      volume: { enabled: true, threshold: 1.5 }
    },
    filters: {
      marketHours: true,
      volatility: true,
      liquidity: true,
      correlation: true
    }
  });

  const wsRef = useRef(null);
  const reconnectRef = useRef(null);

  // WebSocket Connection Management
  useEffect(() => {
    if (isConnected) {
      connectWebSocket();
    } else {
      disconnectWebSocket();
    }

    return () => {
      disconnectWebSocket();
      if (reconnectRef.current) clearTimeout(reconnectRef.current);
    };
  }, [isConnected]);

  const connectWebSocket = () => {
    try {
      // Simulate WebSocket connection
      setApiStatus('connecting');
      
      setTimeout(() => {
        setApiStatus('connected');
        startDataStream();
      }, 2000);

    } catch (error) {
      console.error('WebSocket connection failed:', error);
      setApiStatus('error');
      scheduleReconnect();
    }
  };

  const disconnectWebSocket = () => {
    if (wsRef.current) {
      wsRef.current.close();
      wsRef.current = null;
    }
    setApiStatus('disconnected');
  };

  const scheduleReconnect = () => {
    reconnectRef.current = setTimeout(() => {
      if (isConnected) {
        connectWebSocket();
      }
    }, 5000);
  };

  const startDataStream = () => {
    const interval = setInterval(() => {
      if (!isConnected) {
        clearInterval(interval);
        return;
      }

      // Update market data
      setMarketData(prev => {
        const updated = { ...prev };
        Object.keys(updated).forEach(symbol => {
          const data = updated[symbol];
          const changePercent = (Math.random() - 0.5) * 0.002; // 0.2% max change
          const newPrice = data.price * (1 + changePercent);
          
          updated[symbol] = {
            ...data,
            price: Number(newPrice.toFixed(2)),
            bid: Number((newPrice - Math.random() * 5).toFixed(2)),
            ask: Number((newPrice + Math.random() * 5).toFixed(2)),
            lastUpdate: Date.now()
          };
        });
        return updated;
      });

      // Update active positions PnL
      setActivePositions(prev => prev.map(pos => {
        const currentPrice = marketData[pos.symbol]?.price || pos.currentPrice;
        const priceDiff = pos.side === 'LONG' 
          ? currentPrice - pos.entryPrice 
          : pos.entryPrice - currentPrice;
        const unrealizedPnl = priceDiff * pos.size * pos.leverage;
        const roi = (unrealizedPnl / (pos.entryPrice * pos.size)) * 100;

        return {
          ...pos,
          currentPrice,
          unrealizedPnl: Number(unrealizedPnl.toFixed(2)),
          roi: Number(roi.toFixed(1))
        };
      }));

      // Update technical indicators
      updateTechnicalIndicators();
      
      // Update order book
      updateOrderBook();

    }, 1000); // Update every second
  };

  const updateTechnicalIndicators = () => {
    setTechnicalData(prev => {
      const updated = { ...prev };
      Object.keys(updated).forEach(symbol => {
        const data = updated[symbol];
        updated[symbol] = {
          ...data,
          rsi: {
            ...data.rsi,
            value: Math.max(0, Math.min(100, data.rsi.value + (Math.random() - 0.5) * 5))
          },
          macd: {
            ...data.macd,
            macd: data.macd.macd + (Math.random() - 0.5) * 50,
            histogram: data.macd.histogram + (Math.random() - 0.5) * 20
          }
        };
      });
      return updated;
    });
  };

  const updateOrderBook = () => {
    setOrderBook(prev => {
      const currentPrice = marketData['BTCUSDT']?.price || 43847.82;
      const spread = 5;
      
      const newBids = Array.from({ length: 5 }, (_, i) => {
        const price = currentPrice - spread - (i * 2);
        const size = Math.random() * 5 + 0.1;
        return {
          price: Number(price.toFixed(2)),
          size: Number(size.toFixed(2)),
          total: 0
        };
      });

      const newAsks = Array.from({ length: 5 }, (_, i) => {
        const price = currentPrice + spread + (i * 2);
        const size = Math.random() * 5 + 0.1;
        return {
          price: Number(price.toFixed(2)),
          size: Number(size.toFixed(2)),
          total: 0
        };
      });

      // Calculate running totals
      let bidTotal = 0;
      newBids.forEach(bid => {
        bidTotal += bid.size;
        bid.total = Number(bidTotal.toFixed(2));
      });

      let askTotal = 0;
      newAsks.forEach(ask => {
        askTotal += ask.size;
        ask.total = Number(askTotal.toFixed(2));
      });

      return { bids: newBids, asks: newAsks };
    });
  };

  // Trading Functions
  const executeMarketOrder = async (symbol, side, quantity, leverage = 1) => {
    try {
      const price = marketData[symbol]?.price;
      if (!price) throw new Error('Price not available');

      const order = {
        id: `order_${Date.now()}`,
        symbol,
        side,
        type: 'MARKET',
        quantity,
        price,
        leverage,
        status: 'FILLED',
        timestamp: Date.now()
      };

      // Add to positions
      const newPosition = {
        id: `pos_${Date.now()}`,
        symbol,
        side,
        size: quantity,
        entryPrice: price,
        currentPrice: price,
        unrealizedPnl: 0,
        leverage,
        margin: (price * quantity) / leverage,
        liquidationPrice: side === 'LONG' 
          ? price * (1 - (0.8 / leverage))
          : price * (1 + (0.8 / leverage)),
        duration: '0m',
        roi: 0
      };

      setActivePositions(prev => [...prev, newPosition]);
      
      return { success: true, order };
    } catch (error) {
      return { success: false, error: error.message };
    }
  };

  const closePosition = async (positionId) => {
    try {
      const position = activePositions.find(p => p.id === positionId);
      if (!position) throw new Error('Position not found');

      const exitPrice = marketData[position.symbol]?.price;
      if (!exitPrice) throw new Error('Exit price not available');

      const pnl = position.side === 'LONG'
        ? (exitPrice - position.entryPrice) * position.size * position.leverage
        : (position.entryPrice - exitPrice) * position.size * position.leverage;

      const fee = exitPrice * position.size * 0.001; // 0.1% fee
      const netPnl = pnl - fee;

      const trade = {
        id: `trade_${Date.now()}`,
        symbol: position.symbol,
        side: position.side === 'LONG' ? 'SELL' : 'BUY',
        size: position.size,
        entryPrice: position.entryPrice,
        exitPrice,
        pnl: Number(pnl.toFixed(2)),
        fee: Number(fee.toFixed(2)),
        netPnl: Number(netPnl.toFixed(2)),
        duration: position.duration,
        timestamp: Date.now(),
        strategy: 'Manual Close',
        reason: 'User Action'
      };

      setTradeHistory(prev => [trade, ...prev.slice(0, 49)]);
      setActivePositions(prev => prev.filter(p => p.id !== positionId));
      setBalance(prev => ({
        ...prev,
        total: prev.total + netPnl,
        available: prev.available + netPnl,
        pnl: prev.pnl + netPnl,
        dailyPnl: prev.dailyPnl + netPnl
      }));

      return { success: true, trade };
    } catch (error) {
      return { success: false, error: error.message };
    }
  };

  const formatPrice = (price) => {
    return new Intl.NumberFormat('en-US', {
      style: 'currency',
      currency: 'USD',
      minimumFractionDigits: 2,
      maximumFractionDigits: 2
    }).format(price);
  };

  const formatCrypto = (amount) => {
    return new Intl.NumberFormat('en-US', {
      minimumFractionDigits: 2,
      maximumFractionDigits: 8
    }).format(amount);
  };

  const getStatusColor = (status) => {
    switch (status) {
      case 'connected': return 'text-green-400';
      case 'connecting': return 'text-yellow-400';
      case 'error': return 'text-red-400';
      default: return 'text-gray-400';
    }
  };

  const getStatusIcon = (status) => {
    switch (status) {
      case 'connected': return <Wifi className="w-4 h-4" />;
      case 'connecting': return <Clock className="w-4 h-4 animate-spin" />;
      case 'error': return <AlertTriangle className="w-4 h-4" />;
      default: return <Database className="w-4 h-4" />;
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-900 via-slate-900 to-zinc-900 p-4">
      <div className="max-w-[2400px] mx-auto">
        
        {/* Header */}
        <div className="bg-slate-800/80 backdrop-blur-xl rounded-2xl p-6 mb-6 border border-slate-700/50 shadow-2xl">
          <div className="flex items-center justify-between mb-6">
            <div className="flex items-center gap-4">
              <div className="w-16 h-16 bg-gradient-to-r from-cyan-500 via-blue-600 to-purple-700 rounded-2xl flex items-center justify-center shadow-lg">
                <Rocket className="w-8 h-8 text-white" />
              </div>
              <div>
                <h1 className="text-3xl font-bold bg-gradient-to-r from-cyan-400 via-blue-400 to-purple-400 bg-clip-text text-transparent">
                  🚀 Professional Trading Bot
                </h1>
                <p className="text-slate-300 text-lg">سیستم ترید حرفه‌ای با اتصال مستقیم به صرافی</p>
                <div className="flex items-center gap-4 mt-2">
                  <div className={`flex items-center gap-2 px-3 py-1 rounded-full text-sm font-bold ${getStatusColor(apiStatus)} bg-slate-700/50`}>
                    {getStatusIcon(apiStatus)}
                    API {apiStatus.toUpperCase()}
                  </div>
                  <span className="bg-purple-500/20 text-purple-400 px-3 py-1 rounded-full text-sm font-bold">
                    ⚡ Low Latency
                  </span>
                  <span className="bg-cyan-500/20 text-cyan-400 px-3 py-1 rounded-full text-sm font-bold">
                    📊 Live Data
                  </span>
                </div>
              </div>
            </div>
            
            <div className="flex items-center gap-4">
              <button
                onClick={() => setIsConnected(!isConnected)}
                className={`flex items-center gap-3 px-6 py-3 rounded-xl font-bold transition-all shadow-lg ${
                  isConnected 
                    ? 'bg-red-600 hover:bg-red-700 text-white' 
                    : 'bg-green-600 hover:bg-green-700 text-white'
                }`}
              >
                {isConnected ? <Database className="w-5 h-5" /> : <Wifi className="w-5 h-5" />}
                {isConnected ? 'قطع اتصال' : 'اتصال API'}
              </button>
              
              <button
                onClick={() => setIsActive(!isActive)}
                disabled={!isConnected || apiStatus !== 'connected'}
                className={`flex items-center gap-3 px-6 py-3 rounded-xl font-bold transition-all shadow-lg disabled:opacity-50 disabled:cursor-not-allowed ${
                  isActive 
                    ? 'bg-orange-600 hover:bg-orange-700 text-white' 
                    : 'bg-blue-600 hover:bg-blue-700 text-white'
                }`}
              >
                {isActive ? <Pause className="w-5 h-5" /> : <Play className="w-5 h-5" />}
                {isActive ? 'توقف ترید' : 'شروع ترید'}
              </button>
            </div>
          </div>

          {/* Portfolio Summary */}
          <div className="grid grid-cols-2 md:grid-cols-4 lg:grid-cols-8 gap-4">
            <div className="bg-gradient-to-br from-green-600/20 to-green-800/20 border border-green-500/30 rounded-xl p-4">
              <div className="flex items-center gap-2 mb-2">
                <DollarSign className="w-5 h-5 text-green-400" />
                <span className="text-green-300 text-sm">کل موجودی</span>
              </div>
              <p className="text-xl font-bold text-white">{formatPrice(balance.total)}</p>
              <p className="text-green-400 text-xs">{formatPrice(balance.pnl)} PnL</p>
            </div>
            
            <div className="bg-gradient-to-br from-blue-600/20 to-blue-800/20 border border-blue-500/30 rounded-xl p-4">
              <div className="flex items-center gap-2 mb-2">
                <TrendingUp className="w-5 h-5 text-blue-400" />
                <span className="text-blue-300 text-sm">در دسترس</span>
              </div>
              <p className="text-xl font-bold text-white">{formatPrice(balance.available)}</p>
              <p className="text-slate-400 text-xs">قابل معامله</p>
            </div>
            
            <div className="bg-gradient-to-br from-yellow-600/20 to-yellow-800/20 border border-yellow-500/30 rounded-xl p-4">
              <div className="flex items-center gap-2 mb-2">
                <Shield className="w-5 h-5 text-yellow-400" />
                <span className="text-yellow-300 text-sm">مارژین</span>
              </div>
              <p className="text-xl font-bold text-white">{formatPrice(balance.locked)}</p>
              <p className="text-slate-400 text-xs">قفل شده</p>
            </div>
            
            <div className="bg-gradient-to-br from-purple-600/20 to-purple-800/20 border border-purple-500/30 rounded-xl p-4">
              <div className="flex items-center gap-2 mb-2">
                <Award className="w-5 h-5 text-purple-400" />
                <span className="text-purple-300 text-sm">نرخ برد</span>
              </div>
              <p className="text-xl font-bold text-white">{tradingMetrics.winRate.toFixed(1)}%</p>
              <p className="text-slate-400 text-xs">{tradingMetrics.totalTrades} معامله</p>
            </div>
            
            <div className="bg-gradient-to-br from-cyan-600/20 to-cyan-800/20 border border-cyan-500/30 rounded-xl p-4">
              <div className="flex items-center gap-2 mb-2">
                <Target className="w-5 h-5 text-cyan-400" />
                <span className="text-cyan-300 text-sm">شارپ</span>
              </div>
              <p className="text-xl font-bold text-white">{tradingMetrics.sharpeRatio}</p>
              <p className="text-slate-400 text-xs">نسبت شارپ</p>
            </div>
            
            <div className="bg-gradient-to-br from-red-600/20 to-red-800/20 border border-red-500/30 rounded-xl p-4">
              <div className="flex items-center gap-2 mb-2">
                <TrendingDown className="w-5 h-5 text-red-400" />
                <span className="text-red-300 text-sm">حداکثر ضرر</span>
              </div>
              <p className="text-xl font-bold text-white">{tradingMetrics.maxDrawdown}%</p>
              <p className="text-slate-400 text-xs">فعلی: {tradingMetrics.currentDrawdown}%</p>
            </div>
            
            <div className="bg-gradient-to-br from-pink-600/20 to-pink-800/20 border border-pink-500/30 rounded-xl p-4">
              <div className="flex items-center gap-2 mb-2">
                <Activity className="w-5 h-5 text-pink-400" />
                <span className="text-pink-300 text-sm">سود روزانه</span>
              </div>
              <p className={`text-xl font-bold ${balance.dailyPnl >= 0 ? 'text-green-400' : 'text-red-400'}`}>
                {formatPrice(balance.dailyPnl)}
              </p>
              <p className="text-slate-400 text-xs">امروز</p>
            </div>
            
            <div className="bg-gradient-to-br from-indigo-600/20 to-indigo-800/20 border border-indigo-500/30 rounded-xl p-4">
              <div className="flex items-center gap-2 mb-2">
                <BarChart3 className="w-5 h-5 text-indigo-400" />
                <span className="text-indigo-300 text-sm">ضریب سود</span>
              </div>
              <p className="text-xl font-bold text-white">{tradingMetrics.profitFactor}</p>
              <p className="text-slate-400 text-xs">PF Ratio</p>
            </div>
          </div>
        </div>

        {/* Main Trading Interface */}
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-6 mb-6">
          
          {/* Market Watch */}
          <div className="lg:col-span-3 bg-slate-800/80 backdrop-blur-xl rounded-2xl p-6 border border-slate-700/50">
            <h2 className="text-xl font-bold text-white mb-4 flex items-center gap-2">
              <Globe className="w-5 h-5 text-cyan-400" />
              بازارهای فعال
            </h2>
            <div className="space-y-3">
              {Object.entries(marketData).map(([symbol, data]) =>