
import React from 'react';

const Card: React.FC<{children: React.ReactNode, className?: string}> = ({ children, className }) => (
  <div className={`bg-[#161B22] border border-gray-700 rounded-lg p-6 ${className}`}>
    {children}
  </div>
);

const DonutChart: React.FC<{ percentage: number, label: string, color: string }> = ({ percentage, label, color }) => {
  const sqSize = 120;
  const strokeWidth = 12;
  const radius = (sqSize - strokeWidth) / 2;
  const viewBox = `0 0 ${sqSize} ${sqSize}`;
  const dashArray = radius * Math.PI * 2;
  const dashOffset = dashArray - (dashArray * percentage) / 100;

  return (
    <div className="flex flex-col items-center">
      <div className="relative flex items-center justify-center" style={{ width: sqSize, height: sqSize }}>
        <svg width={sqSize} height={sqSize} viewBox={viewBox}>
          <circle className="text-gray-700" cx={sqSize / 2} cy={sqSize / 2} r={radius} strokeWidth={`${strokeWidth}px`} fill="none" stroke="currentColor" />
          <circle className={color} cx={sqSize / 2} cy={sqSize / 2} r={radius} strokeWidth={`${strokeWidth}px`} transform={`rotate(-90 ${sqSize / 2} ${sqSize / 2})`} style={{ strokeDasharray: dashArray, strokeDashoffset: dashOffset, strokeLinecap: 'round' }} fill="none" stroke="currentColor" />
        </svg>
        <span className="absolute text-2xl font-bold text-white">{percentage}%</span>
      </div>
      <p className="text-sm text-gray-400 mt-2">{label}</p>
    </div>
  );
};

const Reports: React.FC = () => {
    const progressData = [
        { phase: 'Foundation', progress: 100, status: 'Completed', days: 14 },
        { phase: 'Framing', progress: 85, status: 'In Progress', days: 18 },
        { phase: 'MEP', progress: 0, status: 'Pending', days: 0 },
        { phase: 'Finishing', progress: 0, status: 'Pending', days: 0 }
    ];

    const budgetData = [
        { category: 'Materials', budget: 200000, spent: 80000, percentage: 40 },
        { category: 'Labor', budget: 150000, spent: 60000, percentage: 40 },
        { category: 'Equipment', budget: 50000, spent: 20000, percentage: 40 },
        { category: 'Permits', budget: 10000, spent: 5000, percentage: 50 }
    ];

    return (
        <div className="p-8 space-y-8">
            <header className="flex justify-between items-center">
                <div>
                    <h1 className="text-3xl font-bold text-white">Project Reports</h1>
                    <p className="text-gray-400">Grand Lake Residence - Comprehensive Analytics</p>
                </div>
                <div className="flex space-x-2">
                    <button className="px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded transition-colors">
                        Export PDF
                    </button>
                    <button className="px-4 py-2 bg-gray-700 hover:bg-gray-600 text-white rounded transition-colors">
                        Export Excel
                    </button>
                </div>
            </header>

            <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
                {progressData.map((item, index) => (
                    <Card key={index}>
                        <h3 className="text-sm font-semibold text-gray-400 mb-2">{item.phase}</h3>
                        <DonutChart 
                            percentage={item.progress} 
                            label={item.status}
                            color={item.progress === 100 ? 'text-green-500' : item.progress > 0 ? 'text-blue-500' : 'text-gray-600'}
                        />
                        <p className="text-xs text-gray-500 mt-2">{item.days} days</p>
                    </Card>
                ))}
            </div>

            <Card>
                <h2 className="text-xl font-semibold text-white mb-4">Budget Breakdown</h2>
                <div className="space-y-4">
                    {budgetData.map((item, index) => (
                        <div key={index}>
                            <div className="flex justify-between text-sm mb-2">
                                <span className="text-gray-300">{item.category}</span>
                                <span className="text-white">${item.spent.toLocaleString()} / ${item.budget.toLocaleString()}</span>
                            </div>
                            <div className="w-full bg-gray-700 rounded-full h-2">
                                <div 
                                    className={`h-2 rounded-full ${item.percentage < 50 ? 'bg-green-500' : item.percentage < 75 ? 'bg-yellow-500' : 'bg-red-500'}`}
                                    style={{width: `${item.percentage}%`}}
                                ></div>
                            </div>
                        </div>
                    ))}
                </div>
            </Card>

            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                <Card>
                    <h2 className="text-lg lg:text-xl font-semibold text-white mb-4">Project Timeline</h2>
                    <div className="space-y-2 lg:space-y-3">
                        <div className="flex items-center">
                            <div className="w-2.5 h-2.5 lg:w-3 lg:h-3 rounded-full bg-green-500 mr-2 lg:mr-3 flex-shrink-0"></div>
                            <div className="flex-1 min-w-0">
                                <p className="text-xs lg:text-sm text-white truncate">Foundation - Completed</p>
                                <p className="text-gray-500 text-[10px] lg:text-xs truncate">Completed on schedule</p>
                            </div>
                            <span className="text-[10px] lg:text-xs text-gray-400 flex-shrink-0 ml-2">Feb 1 - 14</span>
                        </div>
                        <div className="flex items-center">
                            <div className="w-2.5 h-2.5 lg:w-3 lg:h-3 rounded-full bg-blue-500 mr-2 lg:mr-3 flex-shrink-0"></div>
                            <div className="flex-1 min-w-0">
                                <p className="text-xs lg:text-sm text-white truncate">Framing - In Progress</p>
                                <p className="text-gray-500 text-[10px] lg:text-xs truncate">85% complete</p>
                            </div>
                            <span className="text-[10px] lg:text-xs text-gray-400 flex-shrink-0 ml-2">Feb 15 - Mar 7</span>
                        </div>
                        <div className="flex items-center">
                            <div className="w-2.5 h-2.5 lg:w-3 lg:h-3 rounded-full bg-gray-600 mr-2 lg:mr-3 flex-shrink-0"></div>
                            <div className="flex-1 min-w-0">
                                <p className="text-xs lg:text-sm text-gray-400 truncate">MEP - Pending</p>
                                <p className="text-gray-500 text-[10px] lg:text-xs truncate">Scheduled to start</p>
                            </div>
                            <span className="text-[10px] lg:text-xs text-gray-500 flex-shrink-0 ml-2">Mar 8 - Apr 4</span>
                        </div>
                        <div className="flex items-center">
                            <div className="w-2.5 h-2.5 lg:w-3 lg:h-3 rounded-full bg-gray-600 mr-2 lg:mr-3 flex-shrink-0"></div>
                            <div className="flex-1 min-w-0">
                                <p className="text-xs lg:text-sm text-gray-400 truncate">Finishing - Pending</p>
                                <p className="text-gray-500 text-[10px] lg:text-xs truncate">Scheduled to start</p>
                            </div>
                            <span className="text-[10px] lg:text-xs text-gray-500 flex-shrink-0 ml-2">Apr 5 - May 9</span>
                        </div>
                    </div>
                </Card>

                <Card>
                    <h2 className="text-xl font-semibold text-white mb-4">Risk Assessment</h2>
                    <div className="space-y-3">
                        <div className="flex items-center justify-between p-3 bg-yellow-900/20 rounded-lg border border-yellow-700/50">
                            <div>
                                <p className="text-yellow-300 text-sm font-semibold">Weather Delay</p>
                                <p className="text-gray-400 text-xs">Medium risk</p>
                            </div>
                            <span className="text-yellow-400 text-xs">Schedule impact</span>
                        </div>
                        <div className="flex items-center justify-between p-3 bg-red-900/20 rounded-lg border border-red-700/50">
                            <div>
                                <p className="text-red-300 text-sm font-semibold">Material Shortage</p>
                                <p className="text-gray-400 text-xs">High risk</p>
                            </div>
                            <span className="text-red-400 text-xs">Cost increase</span>
                        </div>
                        <div className="flex items-center justify-between p-3 bg-gray-800 rounded-lg border border-gray-700">
                            <div>
                                <p className="text-green-300 text-sm font-semibold">Inspection Failure</p>
                                <p className="text-gray-400 text-xs">Low risk</p>
                            </div>
                            <span className="text-green-400 text-xs">Mitigated</span>
                        </div>
                    </div>
                </Card>
            </div>

            <Card>
                <h2 className="text-xl font-semibold text-white mb-4">Key Performance Indicators</h2>
                <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
                    <div className="text-center p-4 bg-gray-800 rounded-lg">
                        <p className="text-3xl font-bold text-blue-400">45%</p>
                        <p className="text-sm text-gray-400 mt-1">Project Completion</p>
                    </div>
                    <div className="text-center p-4 bg-gray-800 rounded-lg">
                        <p className="text-3xl font-bold text-green-400">$210K</p>
                        <p className="text-sm text-gray-400 mt-1">Budget Spent</p>
                    </div>
                    <div className="text-center p-4 bg-gray-800 rounded-lg">
                        <p className="text-3xl font-bold text-yellow-400">32</p>
                        <p className="text-sm text-gray-400 mt-1">Days Elapsed</p>
                    </div>
                    <div className="text-center p-4 bg-gray-800 rounded-lg">
                        <p className="text-3xl font-bold text-purple-400">86%</p>
                        <p className="text-sm text-gray-400 mt-1">Risk Score</p>
                    </div>
                </div>
            </Card>
        </div>
    );
};

export default Reports;
