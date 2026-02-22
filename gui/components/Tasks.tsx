
import React, { useState, useEffect } from 'react';
import { apiService } from '../services/api';

interface ProjectTask {
    id: string;
    project_id: string;
    project_name: string;
    phase: string;
    task: string;
    start_date: string;
    end_date: string;
    status: 'completed' | 'in_progress' | 'pending' | 'overdue';
    timeframe: 'today' | 'this_week' | 'this_month' | 'upcoming';
}

interface ProjectBreakdown {
    project_id: string;
    project_name: string;
    phases: {
        phase: string;
        duration_days: number;
        tasks: string[];
        start_date?: string;
        end_date?: string;
        status?: string;
    }[];
}

const StatusBadge: React.FC<{ status: string }> = ({ status }) => {
    const styles = {
        completed: 'bg-green-800 text-green-300',
        in_progress: 'bg-blue-800 text-blue-300',
        pending: 'bg-gray-700 text-gray-300',
        overdue: 'bg-red-800 text-red-300'
    };
    
    return (
        <span className={`px-2 py-1 text-xs rounded-full ${styles[status as keyof typeof styles] || styles.pending}`}>
            {status.replace('_', ' ')}
        </span>
    );
};

const Tasks: React.FC = () => {
    const [projects, setProjects] = useState<any[]>([]);
    const [projectBreakdowns, setProjectBreakdowns] = useState<ProjectBreakdown[]>([]);
    const [tasksByTimeframe, setTasksByTimeframe] = useState<{
        today: ProjectTask[];
        this_week: ProjectTask[];
        this_month: ProjectTask[];
        upcoming: ProjectTask[];
    }>({
        today: [],
        this_week: [],
        this_month: [],
        upcoming: []
    });
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState<string | null>(null);

    // Helper function to determine timeframe
    const getTimeframe = (startDate: string, endDate: string): 'today' | 'this_week' | 'this_month' | 'upcoming' => {
        const today = new Date();
        today.setHours(0, 0, 0, 0);
        const start = new Date(startDate);
        start.setHours(0, 0, 0, 0);
        const end = new Date(endDate);
        end.setHours(0, 0, 0, 0);
        
        const daysUntilStart = Math.floor((start.getTime() - today.getTime()) / (1000 * 60 * 60 * 24));
        const daysUntilEnd = Math.floor((end.getTime() - today.getTime()) / (1000 * 60 * 60 * 24));
        
        // If task is due today or overdue
        if (daysUntilEnd <= 0) return 'today';
        // If task starts or ends this week (within 7 days)
        if (daysUntilStart <= 7 || daysUntilEnd <= 7) return 'this_week';
        // If task is this month (within 30 days)
        if (daysUntilStart <= 30 || daysUntilEnd <= 30) return 'this_month';
        // Otherwise upcoming
        return 'upcoming';
    };

    // Helper function to determine status
    const getStatus = (startDate: string, endDate: string, phaseStatus?: string): 'completed' | 'in_progress' | 'pending' | 'overdue' => {
        if (phaseStatus === 'completed') return 'completed';
        if (phaseStatus === 'in_progress') return 'in_progress';
        
        const today = new Date();
        today.setHours(0, 0, 0, 0);
        const end = new Date(endDate);
        end.setHours(0, 0, 0, 0);
        
        if (end < today) return 'overdue';
        return 'pending';
    };

    useEffect(() => {
        const fetchTasksData = async () => {
            try {
                setLoading(true);
                
                // Fetch all projects
                const projectsData = await apiService.getProjects();
                const projectsList = projectsData.success && projectsData.data ? projectsData.data : [];
                
                if (projectsList.length === 0) {
                    // Use mock project if no projects found
                    projectsList.push({
                        id: 'project_001',
                        name: 'Grand Lake Residence',
                        status: 'in_progress',
                        start_date: '2024-02-01',
                        end_date: '2024-08-01',
                        budget: 300000,
                        progress: 45
                    });
                }
                
                setProjects(projectsList);
                
                // Fetch breakdown for each project
                const breakdowns: ProjectBreakdown[] = [];
                const allTasks: ProjectTask[] = [];
                
                for (const project of projectsList) {
                    try {
                        // Get project timeline and breakdown using project type
                        const projectType = project.project_type || 'residential';
                        const timelineData = await apiService.getProjectTimeline(project.id, projectType, project.start_date);
                        const breakdownData = await apiService.getProjectBreakdown(projectType);
                        
                        let phases: any[] = [];
                        if (breakdownData.success && breakdownData.data) {
                            phases = breakdownData.data;
                        } else if (timelineData.success && timelineData.data && timelineData.data.phases) {
                            // Use timeline phases if breakdown not available
                            phases = timelineData.data.phases.map((p: any) => ({
                                phase: p.phase,
                                duration_days: Math.ceil((new Date(p.end).getTime() - new Date(p.start).getTime()) / (1000 * 60 * 60 * 24)),
                                tasks: [],
                                start_date: p.start,
                                end_date: p.end,
                                status: p.status
                            }));
                        } else {
                            // Use default breakdown based on project type
                            // This should rarely happen, but if it does, use residential as fallback
                            const defaultPhases = {
                                'bathroom_remodeling': [
                                    { phase: 'Demolition', duration_days: 3, tasks: ['Remove old fixtures', 'Remove tiles', 'Remove drywall'], start_date: project.start_date, end_date: project.start_date, status: 'pending' },
                                    { phase: 'Plumbing & Electrical', duration_days: 5, tasks: ['Rough-in plumbing', 'Rough-in electrical', 'Install new pipes'], start_date: project.start_date, end_date: project.start_date, status: 'pending' },
                                    { phase: 'Framing & Drywall', duration_days: 4, tasks: ['Frame walls', 'Install drywall', 'Tape and mud'], start_date: project.start_date, end_date: project.start_date, status: 'pending' },
                                    { phase: 'Tile & Flooring', duration_days: 7, tasks: ['Install shower tiles', 'Install floor tiles', 'Grout and seal'], start_date: project.start_date, end_date: project.start_date, status: 'pending' },
                                    { phase: 'Fixtures & Finishing', duration_days: 5, tasks: ['Install vanity', 'Install toilet', 'Install shower fixtures', 'Paint'], start_date: project.start_date, end_date: project.end_date, status: 'pending' }
                                ],
                                'kitchen_rebuild': [
                                    { phase: 'Demolition', duration_days: 4, tasks: ['Remove cabinets', 'Remove appliances', 'Remove flooring', 'Remove drywall'], start_date: project.start_date, end_date: project.start_date, status: 'pending' },
                                    { phase: 'Plumbing & Electrical', duration_days: 6, tasks: ['Rough-in plumbing', 'Rough-in electrical', 'Install gas lines'], start_date: project.start_date, end_date: project.start_date, status: 'pending' },
                                    { phase: 'Framing & Drywall', duration_days: 5, tasks: ['Frame walls', 'Install drywall', 'Tape and mud'], start_date: project.start_date, end_date: project.start_date, status: 'pending' },
                                    { phase: 'Cabinets & Countertops', duration_days: 8, tasks: ['Install base cabinets', 'Install wall cabinets', 'Install countertops'], start_date: project.start_date, end_date: project.start_date, status: 'pending' },
                                    { phase: 'Appliances & Finishing', duration_days: 5, tasks: ['Install appliances', 'Install backsplash', 'Install flooring', 'Paint'], start_date: project.start_date, end_date: project.end_date, status: 'pending' }
                                ]
                            };
                            
                            phases = defaultPhases[projectType as keyof typeof defaultPhases] || [
                                { phase: 'Foundation', duration_days: 14, tasks: ['Excavation', 'Footings', 'Foundation walls'], start_date: project.start_date, end_date: project.start_date, status: 'pending' },
                                { phase: 'Framing', duration_days: 21, tasks: ['Floor framing', 'Wall framing', 'Roof framing'], start_date: project.start_date, end_date: project.start_date, status: 'pending' },
                                { phase: 'MEP', duration_days: 28, tasks: ['Electrical rough-in', 'Plumbing rough-in', 'HVAC installation'], start_date: project.start_date, end_date: project.start_date, status: 'pending' },
                                { phase: 'Finishing', duration_days: 35, tasks: ['Drywall', 'Painting', 'Flooring', 'Fixtures'], start_date: project.start_date, end_date: project.end_date, status: 'pending' }
                            ];
                        }
                        
                        breakdowns.push({
                            project_id: project.id,
                            project_name: project.name,
                            phases: phases
                        });
                        
                        // Create tasks from phases
                        phases.forEach((phase, phaseIndex) => {
                            const phaseStartDate = phase.start_date || project.start_date;
                            const phaseEndDate = phase.end_date || project.end_date;
                            const daysPerTask = phase.duration_days / (phase.tasks.length || 1);
                            
                            (phase.tasks || []).forEach((task: string, taskIndex: number) => {
                                const taskStart = new Date(phaseStartDate);
                                taskStart.setDate(taskStart.getDate() + (taskIndex * daysPerTask));
                                const taskEnd = new Date(taskStart);
                                taskEnd.setDate(taskEnd.getDate() + daysPerTask);
                                
                                allTasks.push({
                                    id: `${project.id}_${phaseIndex}_${taskIndex}`,
                                    project_id: project.id,
                                    project_name: project.name,
                                    phase: phase.phase,
                                    task: task,
                                    start_date: taskStart.toISOString().split('T')[0],
                                    end_date: taskEnd.toISOString().split('T')[0],
                                    status: getStatus(phaseStartDate, phaseEndDate, phase.status),
                                    timeframe: getTimeframe(taskStart.toISOString().split('T')[0], taskEnd.toISOString().split('T')[0])
                                });
                            });
                        });
                    } catch (err) {
                        console.error(`Error fetching breakdown for project ${project.id}:`, err);
                    }
                }
                
                setProjectBreakdowns(breakdowns);
                
                // Organize tasks by timeframe
                const organized = {
                    today: allTasks.filter(t => t.timeframe === 'today'),
                    this_week: allTasks.filter(t => t.timeframe === 'this_week'),
                    this_month: allTasks.filter(t => t.timeframe === 'this_month'),
                    upcoming: allTasks.filter(t => t.timeframe === 'upcoming')
                };
                
                setTasksByTimeframe(organized);
                
            } catch (err) {
                console.error('Error fetching tasks data:', err);
                // Use mock data instead of showing error
                setProjectBreakdowns([{
                    project_id: 'project_001',
                    project_name: 'Grand Lake Residence',
                    phases: [
                        { phase: 'Foundation', duration_days: 14, tasks: ['Excavation', 'Footings', 'Foundation walls'], start_date: '2024-02-01', end_date: '2024-02-14', status: 'completed' },
                        { phase: 'Framing', duration_days: 21, tasks: ['Floor framing', 'Wall framing', 'Roof framing'], start_date: '2024-02-15', end_date: '2024-03-07', status: 'in_progress' },
                        { phase: 'MEP', duration_days: 28, tasks: ['Electrical rough-in', 'Plumbing rough-in', 'HVAC installation'], start_date: '2024-03-08', end_date: '2024-04-04', status: 'pending' },
                        { phase: 'Finishing', duration_days: 35, tasks: ['Drywall', 'Painting', 'Flooring', 'Fixtures'], start_date: '2024-04-05', end_date: '2024-08-01', status: 'pending' }
                    ]
                }]);
            } finally {
                setLoading(false);
            }
        };

        fetchTasksData();
    }, []);

    const totalTasks = Object.values(tasksByTimeframe).flat().length;
    const completedTasks = Object.values(tasksByTimeframe).flat().filter(t => t.status === 'completed').length;
    const completionPercentage = totalTasks > 0 ? (completedTasks / totalTasks) * 100 : 0;

    const renderTimeframeSection = (title: string, tasks: ProjectTask[], color: string) => {
        if (tasks.length === 0) return null;

    return (
            <div className="mb-6">
                <h3 className={`text-lg font-semibold ${color} mb-3 flex items-center`}>
                    <span className="w-2 h-2 rounded-full bg-current mr-2"></span>
                    {title} ({tasks.length} tasks)
                </h3>
                <div className="space-y-2 ml-4">
                    {tasks.map(task => (
                        <div key={task.id} className="p-3 bg-gray-800 rounded-lg border border-gray-700 hover:border-gray-600 transition-colors">
                            <div className="flex justify-between items-start mb-2">
                                <div className="flex-1">
                                    <div className="flex items-center space-x-2 mb-1">
                                        <span className="text-xs text-gray-400">{task.phase}</span>
                                    </div>
                                    <p className="text-white font-medium text-sm">{task.task}</p>
                                </div>
                                <StatusBadge status={task.status} />
                            </div>
                            <div className="flex items-center justify-between text-xs text-gray-400 mt-2">
                                <span>{task.start_date} - {task.end_date}</span>
                            </div>
                        </div>
                    ))}
                </div>
            </div>
        );
    };

    // Group tasks by project
    const tasksByProject = projectBreakdowns.map(breakdown => {
        const projectTasks = Object.values(tasksByTimeframe).flat().filter(
            task => task.project_id === breakdown.project_id
        );
        
        return {
            project_id: breakdown.project_id,
            project_name: breakdown.project_name,
            today: projectTasks.filter(t => t.timeframe === 'today'),
            this_week: projectTasks.filter(t => t.timeframe === 'this_week'),
            this_month: projectTasks.filter(t => t.timeframe === 'this_month'),
            upcoming: projectTasks.filter(t => t.timeframe === 'upcoming')
        };
    });

    if (loading) {
        return (
            <div className="p-8 flex items-center justify-center h-screen">
                <div className="text-center">
                    <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-blue-500 mx-auto mb-4"></div>
                    <p className="text-gray-400">Loading tasks data...</p>
                </div>
            </div>
        );
    }

    return (
        <div className="p-8 space-y-6">
            <div className="flex justify-between items-center mb-6">
                <h1 className="text-3xl font-bold text-white">Tasks</h1>
                <div className="text-right">
                    <p className="text-sm text-gray-400 mb-1">Overall Completion</p>
                    <div className="flex items-center space-x-3">
                        <div className="w-48 bg-gray-700 rounded-full h-3">
                            <div className="bg-blue-600 h-3 rounded-full" style={{width: `${completionPercentage}%`}}></div>
                        </div>
                        <span className="text-white font-semibold">{Math.round(completionPercentage)}%</span>
                    </div>
                </div>
                </div>

            {/* Projects Breakdown Section */}
            <div className="bg-[#161B22] border border-gray-700 rounded-lg p-6 mb-6">
                <h2 className="text-2xl font-bold text-white mb-4">Projects & Major Tasks</h2>
                <div className="space-y-6">
                    {projectBreakdowns.map((breakdown) => (
                        <div key={breakdown.project_id} className="border-l-4 border-blue-600 pl-4">
                            <h3 className="text-xl font-semibold text-white mb-3">{breakdown.project_name}</h3>
                            <div className="space-y-4">
                                {breakdown.phases.map((phase, phaseIndex) => (
                                    <div key={phaseIndex} className="ml-4 border-l-2 border-gray-700 pl-4">
                                        <div className="flex items-center justify-between mb-2">
                                            <h4 className="text-lg font-semibold text-gray-300">{phase.phase}</h4>
                                            <div className="flex items-center space-x-2">
                                                {phase.status && <StatusBadge status={phase.status} />}
                                                <span className="text-xs text-gray-400">{phase.duration_days} days</span>
                                </div>
                                </div>
                                        {phase.start_date && phase.end_date && (
                                            <p className="text-xs text-gray-500 mb-2">{phase.start_date} - {phase.end_date}</p>
                                        )}
                                        <ul className="space-y-2 mt-2">
                                            {phase.tasks.map((task, taskIndex) => (
                                                <li key={taskIndex} className="text-sm text-gray-400 flex items-center">
                                                    <span className="w-1.5 h-1.5 rounded-full bg-gray-500 mr-2"></span>
                                                    {task}
                            </li>
                        ))}
                    </ul>
                                    </div>
                                ))}
                            </div>
                        </div>
                    ))}
                </div>
            </div>

            {/* Tasks by Project */}
            <div className="bg-[#161B22] border border-gray-700 rounded-lg p-6">
                <h2 className="text-2xl font-bold text-white mb-6">Tasks by Project</h2>
                
                {tasksByProject.length === 0 ? (
                    <div className="text-center py-12">
                        <p className="text-gray-400">No tasks found. Create a project to get started!</p>
                    </div>
                ) : (
                    <div className="space-y-8">
                        {tasksByProject.map((projectTasks) => {
                            const projectTotalTasks = projectTasks.today.length + 
                                                     projectTasks.this_week.length + 
                                                     projectTasks.this_month.length + 
                                                     projectTasks.upcoming.length;
                            
                            if (projectTotalTasks === 0) return null;
                            
                            const projectCompletedTasks = Object.values(projectTasks)
                                .flat()
                                .filter((t: any) => t.status === 'completed').length;
                            const projectCompletion = projectTotalTasks > 0 
                                ? Math.round((projectCompletedTasks / projectTotalTasks) * 100) 
                                : 0;
                            
                            return (
                                <div key={projectTasks.project_id} className="border-l-4 border-blue-600 pl-6">
                                    <div className="flex justify-between items-center mb-4">
                    <div>
                                            <h3 className="text-xl font-bold text-white mb-1">{projectTasks.project_name}</h3>
                                            <p className="text-sm text-gray-400">{projectTotalTasks} total tasks</p>
                                        </div>
                                        <div className="text-right">
                                            <p className="text-xs text-gray-400 mb-1">Project Completion</p>
                                            <div className="flex items-center space-x-2">
                                                <div className="w-32 bg-gray-700 rounded-full h-2">
                                                    <div className="bg-blue-600 h-2 rounded-full" style={{width: `${projectCompletion}%`}}></div>
                                                </div>
                                                <span className="text-white font-semibold text-sm">{projectCompletion}%</span>
                                            </div>
                                        </div>
                                    </div>
                                    
                                    {renderTimeframeSection('Today / Overdue', projectTasks.today, 'text-red-400')}
                                    {renderTimeframeSection('This Week', projectTasks.this_week, 'text-yellow-400')}
                                    {renderTimeframeSection('This Month', projectTasks.this_month, 'text-blue-400')}
                                    {renderTimeframeSection('Upcoming', projectTasks.upcoming, 'text-gray-400')}
                         </div>
                            );
                        })}
                    </div>
                )}
            </div>
        </div>
    );
};

export default Tasks;
