
import React, { useEffect, useState } from 'react';
import { mockGanttTasks, mockResources } from '../constants';
import type { GanttTask } from '../types';
import { apiService } from '../services/api';

const Card: React.FC<{children: React.ReactNode, className?: string}> = ({ children, className }) => (
  <div className={`bg-[#161B22] border border-gray-700 rounded-lg p-4 lg:p-6 ${className}`}>
    {children}
  </div>
);

const DonutChart: React.FC<{ percentage: number; color: string }> = ({ percentage, color }) => {
  const sqSize = 100; // Smaller on mobile
  const lgSqSize = 120; // Larger on desktop
  const strokeWidth = 10;
  const lgStrokeWidth = 12;
  const radius = (sqSize - strokeWidth) / 2;
  const lgRadius = (lgSqSize - lgStrokeWidth) / 2;
  const viewBox = `0 0 ${sqSize} ${sqSize}`;
  const dashArray = radius * Math.PI * 2;
  const dashOffset = dashArray - (dashArray * percentage) / 100;

  return (
    <div className="relative flex items-center justify-center w-[100px] h-[100px] lg:w-[120px] lg:h-[120px]">
      <svg className="w-full h-full" viewBox={viewBox}>
        <circle
          className="text-gray-700"
          cx={sqSize / 2}
          cy={sqSize / 2}
          r={radius}
          strokeWidth={`${strokeWidth}px`}
          fill="none"
          stroke="currentColor"
        />
        <circle
          className={color}
          cx={sqSize / 2}
          cy={sqSize / 2}
          r={radius}
          strokeWidth={`${strokeWidth}px`}
          transform={`rotate(-90 ${sqSize / 2} ${sqSize / 2})`}
          style={{
            strokeDasharray: dashArray,
            strokeDashoffset: dashOffset,
            strokeLinecap: 'round',
          }}
          fill="none"
          stroke="currentColor"
        />
      </svg>
      <span className="absolute text-xl lg:text-2xl font-bold text-white">{percentage}%</span>
    </div>
  );
};

const GanttChart: React.FC<{ tasks: GanttTask[], totalDays: number }> = ({ tasks, totalDays }) => {
  // On mobile, show fewer days per view and make it scrollable
  const mobileDaysPerView = 7; // Show 1 week at a time on mobile
  
  return (
    <div className="mt-4">
      {/* Mobile: Horizontal scrollable container */}
      <div className="lg:hidden overflow-x-auto -mx-4 px-4 gantt-scroll">
        <div className="inline-block min-w-full">
          <div className="grid gap-y-2" style={{ gridTemplateColumns: `80px repeat(${totalDays}, 20px)` }}>
            {/* Header */}
            <div className="font-bold text-xs text-gray-400 sticky left-0 z-10 bg-[#161B22] py-2 px-2">Task</div>
            {[...Array(totalDays)].map((_, i) => (
              <div key={i} className="text-center text-[10px] text-gray-500 sticky top-0 bg-[#161B22] py-1 border-l border-gray-800 min-w-[20px]">
                {i % 7 === 0 ? `W${Math.floor(i/7)+1}` : ''}
              </div>
            ))}
            
            {/* Rows */}
            {tasks.map(task => (
              <React.Fragment key={task.id}>
                <div className="text-xs truncate pr-2 py-2 flex items-center sticky left-0 z-10 bg-[#161B22] px-2">{task.name}</div>
                <div 
                  className="h-6 rounded flex items-center justify-center text-white text-[10px] font-semibold opacity-90 hover:opacity-100 transition-opacity"
                  style={{ 
                    gridColumn: `${task.start + 1} / ${task.end + 2}`, 
                    gridRow: tasks.indexOf(task) + 2,
                    minWidth: `${(task.end - task.start + 1) * 20}px`
                  }}
                >
                  <div className={`h-full w-full rounded ${task.color} border border-gray-900/20`}></div>
                </div>
              </React.Fragment>
            ))}
          </div>
        </div>
      </div>

      {/* Desktop: Full width view */}
      <div className="hidden lg:block">
        <div className="grid gap-y-2" style={{ gridTemplateColumns: `150px repeat(${totalDays}, 1fr)` }}>
          {/* Header */}
          <div className="font-bold text-sm text-gray-400 sticky top-0 bg-[#161B22] py-2">Task</div>
          {[...Array(totalDays)].map((_, i) => (
            <div key={i} className="text-center text-xs text-gray-500 sticky top-0 bg-[#161B22] py-2 border-l border-gray-800">{`W${Math.floor(i/7)+1} D${i%7+1}`}</div>
          ))}
          
          {/* Rows */}
          {tasks.map(task => (
            <React.Fragment key={task.id}>
              <div className="text-sm truncate pr-2 py-2 flex items-center">{task.name}</div>
              <div 
                className="h-8 rounded flex items-center justify-center text-white text-xs font-semibold opacity-90 hover:opacity-100 transition-opacity"
                style={{ gridColumn: `${task.start + 1} / ${task.end + 2}`, gridRow: tasks.indexOf(task) + 2 }}
              >
                <div className={`h-full w-full rounded ${task.color} border border-gray-900/20`}></div>
              </div>
            </React.Fragment>
          ))}
        </div>
      </div>
    </div>
  );
};


const Dashboard: React.FC = () => {
  const TOTAL_GANTT_DAYS = 28;
  
  const [projectName, setProjectName] = useState('Grand Lake Residence');
  const [nextMilestone, setNextMilestone] = useState('Plumbing Rough-in Inspection (1 day)');
  const [status, setStatus] = useState('On Track');
  const [budgetPercentage, setBudgetPercentage] = useState(86);
  const [budgetUsed, setBudgetUsed] = useState(1290000);
  const [budgetTotal, setBudgetTotal] = useState(1500000);
  const [riskPercentage, setRiskPercentage] = useState(86);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchDashboardData = async () => {
      try {
        setLoading(true);
        
        // Fetch dashboard overview
        const overview = await apiService.getDashboardOverview();
        if (overview.success && overview.data) {
          const budgetPct = overview.data.total_budget > 0 
            ? Math.round((overview.data.spent_budget / overview.data.total_budget) * 100)
            : 0;
          setBudgetPercentage(budgetPct);
          setBudgetUsed(overview.data.spent_budget);
          setBudgetTotal(overview.data.total_budget);
        } else {
          // Keep default values if API fails
          console.log('Using default dashboard values');
        }

        // Fetch risk assessment
        const risks = await apiService.getRiskAssessment();
        if (risks.success && risks.data) {
          // Calculate risk percentage based on risk levels
          const totalRisks = risks.data.high_risks + risks.data.medium_risks + risks.data.low_risks;
          if (totalRisks > 0) {
            const riskScore = (risks.data.high_risks * 3 + risks.data.medium_risks * 2 + risks.data.low_risks) / (totalRisks * 3) * 100;
            setRiskPercentage(Math.round(riskScore * 100));
          }
        } else {
          // Keep default risk percentage if API fails
          console.log('Using default risk percentage');
        }
        
      } catch (err) {
        console.error('Error fetching dashboard data:', err);
        // Use mock data - don't show error
        console.log('Using mock data due to API error');
      } finally {
        setLoading(false);
      }
    };

    fetchDashboardData();
  }, []);

  if (loading) {
    return (
      <div className="p-8 flex items-center justify-center h-screen">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-blue-500 mx-auto mb-4"></div>
          <p className="text-gray-400">Loading dashboard data...</p>
        </div>
      </div>
    );
  }


  return (
    <div className="p-4 lg:p-8 space-y-6 lg:space-y-8">
      <header className="flex flex-col lg:flex-row lg:justify-between lg:items-center gap-4">
        <div>
          <h1 className="text-2xl lg:text-3xl font-bold text-white">{projectName}</h1>
          <p className="text-sm lg:text-base text-gray-400">Next Milestone: {nextMilestone}</p>
        </div>
        <div className="flex items-center space-x-4">
           <span className={`text-xs lg:text-sm font-medium px-2 lg:px-3 py-1 rounded-full ${
             status === 'On Track' ? 'bg-green-900 text-green-300' : 
             status === 'At Risk' ? 'bg-yellow-900 text-yellow-300' : 
             'bg-red-900 text-red-300'
           }`}>Status: {status}</span>
        </div>
      </header>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-4 lg:gap-8">
        <Card className="lg:col-span-2 overflow-hidden">
            <div className="flex items-center justify-between mb-4">
              <h2 className="text-lg lg:text-xl font-semibold text-white">Project Timeline</h2>
              <span className="lg:hidden text-xs text-gray-400">← Scroll horizontally →</span>
            </div>
            <GanttChart tasks={mockGanttTasks} totalDays={TOTAL_GANTT_DAYS}/>
        </Card>
        
        <div className="space-y-4 lg:space-y-8">
          <Card>
            <h2 className="text-lg lg:text-xl font-semibold text-white mb-4">Risk Assessment</h2>
            <div className="flex flex-col lg:flex-row items-center lg:items-start space-y-4 lg:space-y-0 lg:space-x-6">
              <DonutChart percentage={riskPercentage} color="text-yellow-500" />
              <div className="text-center lg:text-left">
                 <p className="text-3xl lg:text-4xl font-bold text-white">{riskPercentage}% <span className="text-base lg:text-lg font-normal text-gray-400">Risk Score</span></p>
                 <ul className="mt-2 text-xs lg:text-sm space-y-1 text-gray-400">
                     <li><span className="text-yellow-400">&#9679;</span> Material Delays</li>
                     <li><span className="text-orange-400">&#9679;</span> Weather Events</li>
                     <li><span className="text-red-400">&#9679;</span> Inspection Failure</li>
                 </ul>
              </div>
            </div>
          </Card>
          <Card>
              <h2 className="text-lg lg:text-xl font-semibold text-white mb-4">Budget</h2>
              <div className="flex flex-col lg:flex-row items-center lg:items-start space-y-4 lg:space-y-0 lg:space-x-6">
                <DonutChart percentage={budgetPercentage} color="text-blue-500" />
                 <div className="text-center lg:text-left">
                     <p className="text-3xl lg:text-4xl font-bold text-white">{budgetPercentage}% <span className="text-base lg:text-lg font-normal text-gray-400">Used</span></p>
                     <p className="text-gray-400 text-xs lg:text-sm mt-1">${budgetUsed.toLocaleString()} / ${budgetTotal.toLocaleString()}</p>
                 </div>
              </div>
          </Card>
        </div>
      </div>
      
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4 lg:gap-8">
          <Card>
              <h2 className="text-lg lg:text-xl font-semibold text-white mb-4">Resource Allocation</h2>
              <ul className="space-y-3 lg:space-y-4">
                  {mockResources.map(resource => (
                      <li key={resource.name} className="flex items-center">
                          <img src={resource.avatar} alt={resource.name} className="w-8 h-8 lg:w-10 lg:h-10 rounded-full mr-3 lg:mr-4"/>
                          <div>
                              <p className="text-sm lg:text-base font-medium text-white">{resource.name}</p>
                              <p className="text-xs lg:text-sm text-gray-400">{resource.role}</p>
                          </div>
                      </li>
                  ))}
              </ul>
          </Card>
          <Card>
              <h2 className="text-lg lg:text-xl font-semibold text-white mb-4">Critical Path</h2>
              <p className="text-xs lg:text-sm text-gray-400 mb-4">The sequence of stages determining the minimum time needed for the project.</p>
              <div className="flex flex-wrap gap-2 lg:gap-4">
                  <span className="px-2 lg:px-3 py-1 text-xs lg:text-sm font-medium rounded-full bg-blue-900 text-blue-300">Foundation</span>
                  <span className="px-2 lg:px-3 py-1 text-xs lg:text-sm font-medium rounded-full bg-green-900 text-green-300">Framing</span>
                  <span className="px-2 lg:px-3 py-1 text-xs lg:text-sm font-medium rounded-full bg-yellow-900 text-yellow-300">Electrical</span>
                  <span className="px-2 lg:px-3 py-1 text-xs lg:text-sm font-medium rounded-full bg-gray-700 text-gray-300">Finishing</span>
              </div>
          </Card>
      </div>
    </div>
  );
};

export default Dashboard;
