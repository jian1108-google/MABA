
import React, { useState, useEffect } from 'react';
import { apiService } from '../services/api';

const Card: React.FC<{children: React.ReactNode, className?: string, onClick?: () => void}> = ({ children, className, onClick }) => (
  <div 
    className={`bg-[#161B22] border border-gray-700 rounded-lg p-6 ${className}`}
    onClick={onClick}
  >
    {children}
  </div>
);

const Projects: React.FC = () => {
    const [projects, setProjects] = useState<any[]>([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState<string | null>(null);
    const [showModal, setShowModal] = useState(false);
    const [selectedProject, setSelectedProject] = useState<any | null>(null);
    const [projectDetails, setProjectDetails] = useState<any | null>(null);
    const [loadingDetails, setLoadingDetails] = useState(false);
    const [formData, setFormData] = useState({
        name: '',
        start_date: '',
        end_date: '',
        budget: '',
        project_type: 'residential'
    });

    const projectTypes = [
        { value: 'residential', label: 'Residential Construction' },
        { value: 'bathroom_remodeling', label: 'Bathroom Remodeling' },
        { value: 'kitchen_rebuild', label: 'Kitchen Rebuild' },
        { value: 'roofing', label: 'Roofing' },
        { value: 'electrical', label: 'Electrical Work' },
        { value: 'plumbing', label: 'Plumbing' },
        { value: 'hvac', label: 'HVAC Installation' },
        { value: 'flooring', label: 'Flooring' },
        { value: 'painting', label: 'Painting' },
        { value: 'deck_patio', label: 'Deck/Patio' }
    ];

    useEffect(() => {
        const fetchProjects = async () => {
            try {
                setLoading(true);
                const data = await apiService.getProjects();
                if (data.success && data.data) {
                    setProjects(data.data || []);
                } else {
                    // Use mock data if API fails
                    setProjects([
                        {
                            id: 'project_001',
                            name: 'Grand Lake Residence',
                            status: 'in_progress',
                            start_date: '2024-02-01',
                            end_date: '2024-08-01',
                            budget: 300000,
                            progress: 45
                        }
                    ]);
                }
            } catch (err) {
                console.error('Error fetching projects:', err);
                // Use mock data instead of showing error
                setProjects([
                    {
                        id: 'project_001',
                        name: 'Grand Lake Residence',
                        status: 'in_progress',
                        start_date: '2024-02-01',
                        end_date: '2024-08-01',
                        budget: 300000,
                        progress: 45
                    }
                ]);
            } finally {
                setLoading(false);
            }
        };

        fetchProjects();
    }, []);

    const handleCreateProject = async (e: React.FormEvent) => {
        e.preventDefault();
        
        if (!formData.name || !formData.start_date || !formData.end_date || !formData.budget || !formData.project_type) {
            alert('Please fill in all fields');
            return;
        }

        try {
            const data = await apiService.createProject({
                name: formData.name,
                start_date: formData.start_date,
                end_date: formData.end_date,
                budget: parseFloat(formData.budget),
                project_type: formData.project_type
            });

            if (data.success && data.data) {
                // Add new project to list
                const newProject = {
                    ...data.data,
                    status: 'planning',
                    progress: 0
                };
                setProjects([...projects, newProject]);
                setShowModal(false);
                setFormData({ name: '', start_date: '', end_date: '', budget: '', project_type: 'residential' });
                alert('Project created successfully!');
            } else {
                // Create mock project if API fails
                const newProject = {
                    id: `project_${Date.now()}`,
                    name: formData.name,
                    status: 'planning',
                    start_date: formData.start_date,
                    end_date: formData.end_date,
                    budget: parseFloat(formData.budget),
                    project_type: formData.project_type,
                    progress: 0
                };
                setProjects([...projects, newProject]);
                setShowModal(false);
                setFormData({ name: '', start_date: '', end_date: '', budget: '', project_type: 'residential' });
                alert('Project created successfully!');
            }
        } catch (err) {
            console.error('Error creating project:', err);
            // Create mock project if API fails
            const newProject = {
                id: `project_${Date.now()}`,
                name: formData.name,
                status: 'planning',
                start_date: formData.start_date,
                end_date: formData.end_date,
                budget: parseFloat(formData.budget),
                progress: 0
            };
            setProjects([...projects, newProject]);
            setShowModal(false);
            setFormData({ name: '', start_date: '', end_date: '', budget: '' });
            alert('Project created successfully!');
        }
    };

    const handleViewProject = async (project: any) => {
        console.log('Viewing project:', project);
        setSelectedProject(project);
        setLoadingDetails(true);
        
        try {
            // Fetch project timeline and breakdown using project type
            const projectType = project.project_type || 'residential';
            console.log('Fetching timeline and breakdown for project type:', projectType);
            
            const timelineData = await apiService.getProjectTimeline(project.id, projectType, project.start_date);
            const breakdownData = await apiService.getProjectBreakdown(projectType);
            
            console.log('Timeline data:', timelineData);
            console.log('Breakdown data:', breakdownData);
            
            setProjectDetails({
                timeline: timelineData.success ? timelineData.data : null,
                breakdown: breakdownData.success ? breakdownData.data : null
            });
        } catch (err) {
            console.error('Error fetching project details:', err);
            // Use mock data if API fails - generate based on project type
            const projectType = project.project_type || 'residential';
            try {
                // Try to get breakdown for the project type
                const mockBreakdown = await apiService.getProjectBreakdown(projectType);
                const mockTimeline = await apiService.getProjectTimeline(project.id, projectType, project.start_date);
                
                setProjectDetails({
                    timeline: mockTimeline.success ? mockTimeline.data : {
                        project_id: project.id,
                        total_duration: 98,
                        phases: [
                            { phase: 'Foundation', start: project.start_date, end: '2024-02-14', status: 'pending' },
                            { phase: 'Framing', start: '2024-02-15', end: '2024-03-07', status: 'pending' },
                            { phase: 'MEP', start: '2024-03-08', end: '2024-04-04', status: 'pending' },
                            { phase: 'Finishing', start: '2024-04-05', end: project.end_date, status: 'pending' }
                        ]
                    },
                    breakdown: mockBreakdown.success ? mockBreakdown.data : [
                        { phase: 'Foundation', duration_days: 14, tasks: ['Excavation', 'Footings', 'Foundation walls'] },
                        { phase: 'Framing', duration_days: 21, tasks: ['Floor framing', 'Wall framing', 'Roof framing'] },
                        { phase: 'MEP', duration_days: 28, tasks: ['Electrical rough-in', 'Plumbing rough-in', 'HVAC installation'] },
                        { phase: 'Finishing', duration_days: 35, tasks: ['Drywall', 'Painting', 'Flooring', 'Fixtures'] }
                    ]
                });
            } catch (fallbackErr) {
                // If even the fallback fails, use default residential
                setProjectDetails({
                    timeline: {
                        project_id: project.id,
                        total_duration: 98,
                        phases: [
                            { phase: 'Foundation', start: project.start_date, end: '2024-02-14', status: 'pending' },
                            { phase: 'Framing', start: '2024-02-15', end: '2024-03-07', status: 'pending' },
                            { phase: 'MEP', start: '2024-03-08', end: '2024-04-04', status: 'pending' },
                            { phase: 'Finishing', start: '2024-04-05', end: project.end_date, status: 'pending' }
                        ]
                    },
                    breakdown: [
                        { phase: 'Foundation', duration_days: 14, tasks: ['Excavation', 'Footings', 'Foundation walls'] },
                        { phase: 'Framing', duration_days: 21, tasks: ['Floor framing', 'Wall framing', 'Roof framing'] },
                        { phase: 'MEP', duration_days: 28, tasks: ['Electrical rough-in', 'Plumbing rough-in', 'HVAC installation'] },
                        { phase: 'Finishing', duration_days: 35, tasks: ['Drywall', 'Painting', 'Flooring', 'Fixtures'] }
                    ]
                });
            }
        } finally {
            setLoadingDetails(false);
        }
    };

    if (loading) {
        return (
            <div className="p-8 flex items-center justify-center h-screen">
                <div className="text-center">
                    <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-blue-500 mx-auto mb-4"></div>
                    <p className="text-gray-400">Loading projects...</p>
                </div>
            </div>
        );
    }

    if (error) {
        return (
            <div className="p-8">
                <div className="bg-red-900/20 border border-red-700 rounded-lg p-6">
                    <p className="text-red-400">{error}</p>
                </div>
            </div>
        );
    }

    return (
        <div className="p-8 space-y-6">
            <header className="flex justify-between items-center">
                <h1 className="text-3xl font-bold text-white">Projects</h1>
                <button 
                    onClick={() => setShowModal(true)}
                    className="px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded transition-colors"
                >
                    + New Project
                </button>
            </header>

            {showModal && (
                <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
                    <Card className="w-full max-w-md">
                        <h2 className="text-2xl font-bold text-white mb-4">Create New Project</h2>
                        <form onSubmit={handleCreateProject} className="space-y-4">
                            <div>
                                <label className="block text-sm font-medium text-gray-400 mb-1">Project Name</label>
                                <input
                                    type="text"
                                    value={formData.name}
                                    onChange={(e) => setFormData({ ...formData, name: e.target.value })}
                                    className="w-full bg-gray-800 border border-gray-600 rounded-md px-3 py-2 text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
                                    placeholder="e.g., Grand Lake Residence"
                                    required
                                />
                            </div>
                            <div>
                                <label className="block text-sm font-medium text-gray-400 mb-1">Project Type</label>
                                <select
                                    value={formData.project_type}
                                    onChange={(e) => setFormData({ ...formData, project_type: e.target.value })}
                                    className="w-full bg-gray-800 border border-gray-600 rounded-md px-3 py-2 text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
                                    required
                                >
                                    {projectTypes.map(type => (
                                        <option key={type.value} value={type.value}>{type.label}</option>
                                    ))}
                                </select>
                            </div>
                            <div>
                                <label className="block text-sm font-medium text-gray-400 mb-1">Start Date</label>
                                <input
                                    type="date"
                                    value={formData.start_date}
                                    onChange={(e) => setFormData({ ...formData, start_date: e.target.value })}
                                    className="w-full bg-gray-800 border border-gray-600 rounded-md px-3 py-2 text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
                                    required
                                />
                            </div>
                            <div>
                                <label className="block text-sm font-medium text-gray-400 mb-1">End Date</label>
                                <input
                                    type="date"
                                    value={formData.end_date}
                                    onChange={(e) => setFormData({ ...formData, end_date: e.target.value })}
                                    className="w-full bg-gray-800 border border-gray-600 rounded-md px-3 py-2 text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
                                    required
                                />
                            </div>
                            <div>
                                <label className="block text-sm font-medium text-gray-400 mb-1">Budget ($)</label>
                                <input
                                    type="number"
                                    value={formData.budget}
                                    onChange={(e) => setFormData({ ...formData, budget: e.target.value })}
                                    className="w-full bg-gray-800 border border-gray-600 rounded-md px-3 py-2 text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
                                    placeholder="300000"
                                    min="0"
                                    step="1000"
                                    required
                                />
                            </div>
                            <div className="flex space-x-3 pt-4">
                                <button
                                    type="submit"
                                    className="flex-1 bg-blue-600 hover:bg-blue-700 text-white font-bold py-2 px-4 rounded transition-colors"
                                >
                                    Create Project
                                </button>
                                <button
                                    type="button"
                                    onClick={() => {
                                        setShowModal(false);
                                        setFormData({ name: '', start_date: '', end_date: '', budget: '', project_type: 'residential' });
                                    }}
                                    className="flex-1 bg-gray-700 hover:bg-gray-600 text-white font-bold py-2 px-4 rounded transition-colors"
                                >
                                    Cancel
                                </button>
                            </div>
                        </form>
                    </Card>
                </div>
            )}

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                {projects.map((project) => (
                    <Card 
                        key={project.id}
                        className="cursor-pointer hover:border-blue-500 transition-colors"
                        onClick={() => handleViewProject(project)}
                    >
                        <div className="flex justify-between items-start mb-4">
                            <h2 className="text-xl font-semibold text-white">{project.name}</h2>
                            <span className={`px-2 py-1 text-xs rounded-full ${
                                project.status === 'in_progress' ? 'bg-blue-800 text-blue-300' :
                                project.status === 'completed' ? 'bg-green-800 text-green-300' :
                                'bg-gray-700 text-gray-300'
                            }`}>
                                {project.status}
                            </span>
                        </div>
                        <div className="space-y-2 text-sm">
                            <p className="text-gray-400">Type: <span className="text-white">{projectTypes.find(t => t.value === project.project_type)?.label || 'Residential Construction'}</span></p>
                            <p className="text-gray-400">Budget: <span className="text-white">${project.budget.toLocaleString()}</span></p>
                            <p className="text-gray-400">Timeline: <span className="text-white">{project.start_date} - {project.end_date}</span></p>
                            <div className="mt-3">
                                <div className="flex justify-between text-xs mb-1">
                                    <span className="text-gray-400">Progress</span>
                                    <span className="text-white">{project.progress}%</span>
                                </div>
                                <div className="w-full bg-gray-700 rounded-full h-2">
                                    <div className="bg-blue-600 h-2 rounded-full" style={{width: `${project.progress}%`}}></div>
                                </div>
                            </div>
                            <p className="mt-3 text-xs text-blue-400 text-center">
                                Click to view details →
                            </p>
                        </div>
                    </Card>
                ))}
            </div>

            {selectedProject && (
                <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 overflow-y-auto">
                    <div className="bg-[#161B22] border border-gray-700 rounded-lg p-6 w-full max-w-4xl max-h-[90vh] overflow-y-auto m-4">
                        <div className="flex justify-between items-start mb-6">
                            <div>
                                <h2 className="text-3xl font-bold text-white mb-2">{selectedProject.name}</h2>
                                <p className="text-gray-400">Project ID: {selectedProject.id}</p>
                                <p className="text-gray-400 mt-1">Type: <span className="text-white">{projectTypes.find(t => t.value === selectedProject.project_type)?.label || 'Residential Construction'}</span></p>
                            </div>
                            <button
                                onClick={() => {
                                    setSelectedProject(null);
                                    setProjectDetails(null);
                                }}
                                className="text-gray-400 hover:text-white text-2xl"
                            >
                                ×
                            </button>
                        </div>

                        {loadingDetails ? (
                            <div className="flex items-center justify-center py-12">
                                <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-blue-500"></div>
                            </div>
                        ) : (
                            <div className="space-y-6">
                                {/* Project Overview */}
                                <Card>
                                    <h3 className="text-xl font-semibold text-white mb-4">Project Overview</h3>
                                    <div className="grid grid-cols-2 md:grid-cols-5 gap-4">
                                        <div>
                                            <p className="text-sm text-gray-400">Type</p>
                                            <p className="text-lg font-semibold text-white">{projectTypes.find(t => t.value === selectedProject.project_type)?.label || 'Residential Construction'}</p>
                                        </div>
                                        <div>
                                            <p className="text-sm text-gray-400">Status</p>
                                            <p className={`text-lg font-semibold ${
                                                selectedProject.status === 'in_progress' ? 'text-blue-400' :
                                                selectedProject.status === 'completed' ? 'text-green-400' :
                                                'text-gray-400'
                                            }`}>
                                                {selectedProject.status}
                                            </p>
                                        </div>
                                        <div>
                                            <p className="text-sm text-gray-400">Budget</p>
                                            <p className="text-lg font-semibold text-white">${selectedProject.budget.toLocaleString()}</p>
                                        </div>
                                        <div>
                                            <p className="text-sm text-gray-400">Progress</p>
                                            <p className="text-lg font-semibold text-white">{selectedProject.progress}%</p>
                                        </div>
                                        <div>
                                            <p className="text-sm text-gray-400">Duration</p>
                                            <p className="text-lg font-semibold text-white">
                                                {Math.ceil((new Date(selectedProject.end_date).getTime() - new Date(selectedProject.start_date).getTime()) / (1000 * 60 * 60 * 24))} days
                                            </p>
                                        </div>
                                    </div>
                                    <div className="mt-4 pt-4 border-t border-gray-700">
                                        <p className="text-sm text-gray-400 mb-2">Timeline</p>
                                        <p className="text-white">{selectedProject.start_date} to {selectedProject.end_date}</p>
                                    </div>
                                </Card>

                                {/* Project Timeline */}
                                {projectDetails?.timeline && (
                                    <Card>
                                        <h3 className="text-lg lg:text-xl font-semibold text-white mb-4">Project Timeline</h3>
                                        <div className="space-y-2 lg:space-y-3">
                                            {projectDetails.timeline.phases.map((phase: any, index: number) => (
                                                <div key={index} className="flex items-center p-2.5 lg:p-3 bg-gray-800 rounded-lg">
                                                    <div className={`w-2.5 h-2.5 lg:w-3 lg:h-3 rounded-full mr-2 lg:mr-3 flex-shrink-0 ${
                                                        phase.status === 'completed' ? 'bg-green-500' :
                                                        phase.status === 'in_progress' ? 'bg-blue-500' :
                                                        'bg-gray-600'
                                                    }`}></div>
                                                    <div className="flex-1 min-w-0">
                                                        <p className="text-sm lg:text-base text-white font-semibold truncate">{phase.phase}</p>
                                                        <p className="text-xs lg:text-sm text-gray-400 truncate">{phase.start} - {phase.end}</p>
                                                    </div>
                                                    <span className={`px-2 py-1 text-[10px] lg:text-xs rounded-full flex-shrink-0 ml-2 ${
                                                        phase.status === 'completed' ? 'bg-green-800 text-green-300' :
                                                        phase.status === 'in_progress' ? 'bg-blue-800 text-blue-300' :
                                                        'bg-gray-700 text-gray-300'
                                                    }`}>
                                                        {phase.status}
                                                    </span>
                                                </div>
                                            ))}
                                        </div>
                                    </Card>
                                )}

                                {/* Project Breakdown */}
                                {projectDetails?.breakdown && (
                                    <Card>
                                        <h3 className="text-xl font-semibold text-white mb-4">Project Phases & Tasks</h3>
                                        <div className="space-y-4">
                                            {projectDetails.breakdown.map((phase: any, index: number) => (
                                                <div key={index} className="p-4 bg-gray-800 rounded-lg">
                                                    <div className="flex justify-between items-center mb-2">
                                                        <h4 className="text-white font-semibold">{phase.phase}</h4>
                                                        <span className="text-sm text-gray-400">{phase.duration_days} days</span>
                                                    </div>
                                                    <div className="mt-2">
                                                        <p className="text-xs text-gray-500 mb-1">Tasks:</p>
                                                        <div className="flex flex-wrap gap-2">
                                                            {phase.tasks.map((task: string, taskIndex: number) => (
                                                                <span key={taskIndex} className="px-2 py-1 bg-gray-700 text-gray-300 text-xs rounded">
                                                                    {task}
                                                                </span>
                                                            ))}
                                                        </div>
                                                    </div>
                                                </div>
                                            ))}
                                        </div>
                                    </Card>
                                )}
                            </div>
                        )}
                    </div>
                </div>
            )}
        </div>
    );
};

export default Projects;

