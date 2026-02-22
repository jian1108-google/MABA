
import React, { useState } from 'react';
import type { ViewType } from './types';
import { useAuth } from './contexts/AuthContext';
import Sidebar from './components/Sidebar';
import Dashboard from './components/Dashboard';
import Regulatory from './components/Regulatory';
import Contractors from './components/Contractors';
import Tasks from './components/Tasks';
import Projects from './components/Projects';
import Materials from './components/Materials';
import ConstructionHelp from './components/ConstructionHelp';
import ConstructionGuidance from './components/ConstructionGuidance';
import Reports from './components/Reports';
import Login from './components/Login';
import Profile from './components/Profile';
import { IconReports } from './constants';

const App: React.FC = () => {
  const { user, isLoading } = useAuth();
  const [activeView, setActiveView] = useState<ViewType>('DASHBOARD');
  const [sidebarOpen, setSidebarOpen] = useState(false);

  const renderView = () => {
    switch (activeView) {
      case 'DASHBOARD':
        return <Dashboard />;
      case 'REGULATORY':
        return <Regulatory />;
      case 'CONTRACTORS':
        return <Contractors />;
      case 'TASKS':
        return <Tasks />;
      case 'PROJECTS':
        return <Projects />;
      case 'MATERIALS':
        return <Materials />;
      case 'CONSTRUCTION_HELP':
        return <ConstructionHelp />;
      case 'CONSTRUCTION_GUIDANCE':
        return <ConstructionGuidance />;
      case 'REPORTS':
        return <Reports />;
      case 'PROFILE':
        return <Profile />;
      default:
        return <Dashboard />;
    }
  };

  // Temporary bypass for testing - set VITE_DISABLE_AUTH=true in .env
  const disableAuth = import.meta.env.VITE_DISABLE_AUTH === 'true';
  
  // Show loading state
  if (isLoading && !disableAuth) {
    return (
      <div className="flex items-center justify-center h-screen bg-[#0D1117]">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-500 mx-auto mb-4"></div>
          <p className="text-gray-400">Loading...</p>
        </div>
      </div>
    );
  }

  // Show login if not authenticated (unless auth is disabled)
  if (!user && !disableAuth) {
    return <Login />;
  }

  // Show main app if authenticated
  return (
    <div className="flex h-screen bg-[#0D1117] text-gray-300 font-sans overflow-hidden">
      {/* Mobile Menu Button */}
      <button
        onClick={() => setSidebarOpen(!sidebarOpen)}
        className="lg:hidden fixed top-4 left-4 z-50 p-2 bg-[#161B22] rounded-lg text-white hover:bg-gray-700 transition-colors"
        aria-label="Toggle menu"
      >
        <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          {sidebarOpen ? (
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
          ) : (
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 6h16M4 12h16M4 18h16" />
          )}
        </svg>
      </button>

      {/* Mobile Overlay */}
      {sidebarOpen && (
        <div
          className="lg:hidden fixed inset-0 bg-black bg-opacity-50 z-40"
          onClick={() => setSidebarOpen(false)}
        />
      )}

      {/* Sidebar */}
      <div
        className={`
          fixed lg:static inset-y-0 left-0 z-40
          transform transition-transform duration-300 ease-in-out
          ${sidebarOpen ? 'translate-x-0' : '-translate-x-full lg:translate-x-0'}
        `}
      >
        <Sidebar 
          activeView={activeView} 
          setActiveView={(view) => {
            setActiveView(view);
            setSidebarOpen(false); // Close sidebar on mobile after selection
          }} 
        />
      </div>

      {/* Main Content */}
      <main className="flex-1 overflow-y-auto lg:ml-0">
        <div className="p-4 lg:p-8">
          {renderView()}
        </div>
      </main>
    </div>
  );
};

interface ComingSoonViewProps {
    title: string;
}
const ComingSoonView: React.FC<ComingSoonViewProps> = ({ title }) => (
    <div className="flex flex-col items-center justify-center h-full text-center p-8">
        <IconReports className="w-24 h-24 text-gray-600 mb-4" />
        <h1 className="text-3xl font-bold text-white mb-2">{title} Page</h1>
        <p className="text-lg text-gray-400">This feature is currently under construction.</p>
        <p className="text-gray-500 mt-1">Please check back later!</p>
    </div>
);


export default App;
