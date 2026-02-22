
import React, { useState, useEffect } from 'react';
import { apiService } from '../services/api';

const Card: React.FC<{children: React.ReactNode, className?: string}> = ({ children, className }) => (
  <div className={`bg-[#161B22] border border-gray-700 rounded-lg p-6 ${className}`}>
    {children}
  </div>
);

const ConstructionGuidance: React.FC = () => {
    const [phases, setPhases] = useState<any[]>([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState<string | null>(null);

    useEffect(() => {
        const fetchPhases = async () => {
            try {
                setLoading(true);
                const data = await apiService.getConstructionPhases('medium', 'residential');
                if (data.success && data.data) {
                    setPhases(data.data.phases || []);
                } else {
                    // Use default phases if API fails
                    setPhases([
                        {
                            phase_id: 'foundation',
                            name: 'Foundation',
                            description: 'Building the foundation and basement',
                            duration_weeks: 2,
                            steps: [
                                'Site preparation and excavation',
                                'Footing installation',
                                'Foundation wall construction',
                                'Waterproofing and drainage'
                            ],
                            tools: ['Excavator', 'Concrete mixer', 'Rebar cutter', 'Level'],
                            materials: ['Concrete', 'Rebar', 'Gravel', 'Waterproofing membrane'],
                            safety_notes: ['Wear hard hats', 'Check for utilities', 'Proper shoring']
                        },
                        {
                            phase_id: 'framing',
                            name: 'Framing',
                            description: 'Building the structural frame',
                            duration_weeks: 3,
                            steps: [
                                'Floor framing',
                                'Wall framing',
                                'Roof framing',
                                'Sheathing installation'
                            ],
                            tools: ['Circular saw', 'Nail gun', 'Level', 'Square'],
                            materials: ['Lumber', 'Plywood', 'Nails', 'Hardware'],
                            safety_notes: ['Fall protection', 'Proper lifting techniques', 'Eye protection']
                        }
                    ]);
                }
            } catch (err) {
                console.error('Error fetching phases:', err);
                // Use default phases instead of showing error
                setPhases([
                    {
                        phase_id: 'foundation',
                        name: 'Foundation',
                        description: 'Building the foundation and basement',
                        duration_weeks: 2,
                        steps: [
                            'Site preparation and excavation',
                            'Footing installation',
                            'Foundation wall construction'
                        ],
                        tools: ['Excavator', 'Concrete mixer', 'Level'],
                        materials: ['Concrete', 'Rebar', 'Gravel'],
                        safety_notes: ['Wear hard hats', 'Check for utilities']
                    },
                    {
                        phase_id: 'framing',
                        name: 'Framing',
                        description: 'Building the structural frame',
                        duration_weeks: 3,
                        steps: [
                            'Floor framing',
                            'Wall framing',
                            'Roof framing'
                        ],
                        tools: ['Circular saw', 'Nail gun', 'Level'],
                        materials: ['Lumber', 'Plywood', 'Nails'],
                        safety_notes: ['Fall protection', 'Eye protection']
                    }
                ]);
            } finally {
                setLoading(false);
            }
        };

        fetchPhases();
    }, []);

    const handleCalculateMaterials = async () => {
        const length = parseFloat((document.getElementById('length') as HTMLInputElement).value);
        const width = parseFloat((document.getElementById('width') as HTMLInputElement).value);
        const depth = parseFloat((document.getElementById('depth') as HTMLInputElement).value);

        if (!length || !width || !depth) return;

        try {
            const data = await apiService.calculateMaterials({
                material_type: 'concrete',
                dimensions: { length, width, depth }
            });

            if (data.success && data.data) {
                const volume = data.data.volume_cubic_yards;
                const bags = data.data.bags_80lb;
                const cost = data.data.cost_estimate;
                
                alert(`Material Calculation Results:\n\nVolume: ${volume.toFixed(2)} cubic yards\nBags needed (80lb): ${bags}\nEstimated cost: $${cost.toFixed(2)}`);
            }
        } catch (err) {
            console.error('Error calculating materials:', err);
            setError('Failed to calculate materials');
        }
    };

    if (loading) {
        return (
            <div className="p-8 flex items-center justify-center h-screen">
                <div className="text-center">
                    <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-blue-500 mx-auto mb-4"></div>
                    <p className="text-gray-400">Loading construction guidance...</p>
                </div>
            </div>
        );
    }


    return (
        <div className="p-8 space-y-6">
            <header className="flex justify-between items-center">
                <h1 className="text-3xl font-bold text-white">Construction Guidance</h1>
            </header>

            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                <Card>
                    <h2 className="text-xl font-semibold text-white mb-4">Construction Phases</h2>
                    <div className="space-y-4">
                        {phases.map((phase: any, index: number) => (
                            <div key={index} className="p-4 bg-gray-800 rounded">
                                <h3 className="text-white font-semibold">{phase.name}</h3>
                                <p className="text-gray-400 text-sm">{phase.description}</p>
                                <p className="text-blue-400 mt-2 text-sm">Duration: {phase.duration_weeks} weeks</p>
                                <div className="mt-2">
                                    <p className="text-xs text-gray-500">Tools: {phase.tools?.join(', ')}</p>
                                </div>
                            </div>
                        ))}
                    </div>
                </Card>

                <Card>
                    <h2 className="text-xl font-semibold text-white mb-4">Material Calculator</h2>
                    <form className="space-y-4" onSubmit={(e) => { e.preventDefault(); handleCalculateMaterials(); }}>
                        <div>
                            <label className="block text-sm font-medium text-gray-400 mb-1">Length (ft)</label>
                            <input 
                                id="length"
                                type="number" 
                                step="0.1"
                                className="w-full bg-gray-800 border border-gray-600 rounded-md px-3 py-2 text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
                                placeholder="20"
                            />
                        </div>
                        <div>
                            <label className="block text-sm font-medium text-gray-400 mb-1">Width (ft)</label>
                            <input 
                                id="width"
                                type="number" 
                                step="0.1"
                                className="w-full bg-gray-800 border border-gray-600 rounded-md px-3 py-2 text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
                                placeholder="30"
                            />
                        </div>
                        <div>
                            <label className="block text-sm font-medium text-gray-400 mb-1">Depth (ft)</label>
                            <input 
                                id="depth"
                                type="number" 
                                step="0.1"
                                className="w-full bg-gray-800 border border-gray-600 rounded-md px-3 py-2 text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
                                placeholder="0.5"
                            />
                        </div>
                        <button 
                            type="submit"
                            className="w-full bg-blue-600 hover:bg-blue-700 text-white font-bold py-2 px-4 rounded transition-colors"
                        >
                            Calculate Materials
                        </button>
                    </form>
                </Card>
            </div>
        </div>
    );
};

export default ConstructionGuidance;

