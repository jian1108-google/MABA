
import React, { useState, useEffect } from 'react';
import { apiService } from '../services/api';

const Card: React.FC<{children: React.ReactNode, className?: string}> = ({ children, className }) => (
  <div className={`bg-[#161B22] border border-gray-700 rounded-lg p-6 ${className}`}>
    {children}
  </div>
);

const ConstructionHelp: React.FC = () => {
    const [questions, setQuestions] = useState<any[]>([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState<string | null>(null);

    useEffect(() => {
        const fetchQuestions = async () => {
            try {
                setLoading(true);
                const data = await apiService.getRecentQuestions();
                if (data.success && data.data) {
                    setQuestions(data.data.recent_questions || []);
                } else {
                    // Use sample questions if API fails
                    setQuestions([
                        {
                            question_id: 'q_001',
                            title: 'How to install electrical outlet?',
                            category: 'electrical',
                            status: 'answered',
                            created_at: '2024-01-15T09:00:00Z',
                            ai_response_preview: 'To install an electrical outlet, first turn off power at the breaker...'
                        },
                        {
                            question_id: 'q_002',
                            title: 'Foundation crack repair',
                            category: 'foundation',
                            status: 'answered',
                            created_at: '2024-01-15T08:30:00Z',
                            ai_response_preview: 'Foundation cracks should be evaluated by a structural engineer...'
                        }
                    ]);
                }
            } catch (err) {
                console.error('Error fetching questions:', err);
                // Use sample questions instead of showing error
                setQuestions([
                    {
                        question_id: 'q_001',
                        title: 'How to install electrical outlet?',
                        category: 'electrical',
                        status: 'answered',
                        created_at: '2024-01-15T09:00:00Z',
                        ai_response_preview: 'To install an electrical outlet, first turn off power at the breaker...'
                    },
                    {
                        question_id: 'q_002',
                        title: 'Foundation crack repair',
                        category: 'foundation',
                        status: 'answered',
                        created_at: '2024-01-15T08:30:00Z',
                        ai_response_preview: 'Foundation cracks should be evaluated by a structural engineer...'
                    }
                ]);
            } finally {
                setLoading(false);
            }
        };

        fetchQuestions();
    }, []);

    const handleAskQuestion = async () => {
        const title = (document.getElementById('question-title') as HTMLInputElement).value;
        const description = (document.getElementById('question-description') as HTMLTextAreaElement).value;
        
        if (!title || !description) return;

        try {
            const data = await apiService.askQuestion({
                user_id: 'user_001',
                title,
                description,
                category: 'general_construction',
                priority: 'medium',
                location: 'Newark, NJ',
                project_type: 'residential'
            });

            if (data.success && data.data) {
                alert(`Question submitted!\nAI Response: ${data.data.ai_response?.answer?.substring(0, 100)}...`);
            }
        } catch (err) {
            console.error('Error asking question:', err);
            setError('Failed to submit question');
        }
    };

    if (loading) {
        return (
            <div className="p-8 flex items-center justify-center h-screen">
                <div className="text-center">
                    <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-blue-500 mx-auto mb-4"></div>
                    <p className="text-gray-400">Loading construction help...</p>
                </div>
            </div>
        );
    }


    return (
        <div className="p-8 space-y-6">
            <header className="flex justify-between items-center">
                <h1 className="text-3xl font-bold text-white">Construction Help & Q&A</h1>
            </header>

            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                <Card>
                    <h2 className="text-xl font-semibold text-white mb-4">Ask a Question</h2>
                    <form className="space-y-4" onSubmit={(e) => { e.preventDefault(); handleAskQuestion(); }}>
                        <div>
                            <label className="block text-sm font-medium text-gray-400 mb-1">Question Title</label>
                            <input 
                                id="question-title"
                                type="text" 
                                className="w-full bg-gray-800 border border-gray-600 rounded-md px-3 py-2 text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
                                placeholder="e.g., How to install electrical outlet?"
                            />
                        </div>
                        <div>
                            <label className="block text-sm font-medium text-gray-400 mb-1">Description</label>
                            <textarea 
                                id="question-description"
                                rows={4}
                                className="w-full bg-gray-800 border border-gray-600 rounded-md px-3 py-2 text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
                                placeholder="Describe your question in detail..."
                            />
                        </div>
                        <button 
                            type="submit"
                            className="w-full bg-blue-600 hover:bg-blue-700 text-white font-bold py-2 px-4 rounded transition-colors"
                        >
                            Submit Question
                        </button>
                    </form>
                </Card>

                <Card>
                    <h2 className="text-xl font-semibold text-white mb-4">Recent Questions</h2>
                    <div className="space-y-3 max-h-96 overflow-y-auto">
                        {questions.map((question: any) => (
                            <div key={question.question_id} className="p-3 bg-gray-800 rounded">
                                <p className="text-white font-semibold">{question.title}</p>
                                <p className="text-gray-400 text-sm mt-1">{question.ai_response_preview}</p>
                                <p className="text-xs text-gray-500 mt-2">{question.category} • {question.status}</p>
                            </div>
                        ))}
                    </div>
                </Card>
            </div>
        </div>
    );
};

export default ConstructionHelp;

