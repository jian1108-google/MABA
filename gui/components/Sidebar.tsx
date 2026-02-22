
import React from 'react';
import type { ViewType } from '../types';
import { useAuth } from '../contexts/AuthContext';
import { IconDashboard, IconProjects, IconContractors, IconTasks, IconMaterials, IconConstructionHelp, IconConstructionGuidance, IconReports, IconRegulatory, IconProfile } from '../constants';

interface SidebarProps {
  activeView: ViewType;
  setActiveView: (view: ViewType) => void;
}

const NavItem: React.FC<{
  icon: React.ElementType;
  label: ViewType;
  isActive: boolean;
  onClick: () => void;
}> = ({ icon: Icon, label, isActive, onClick }) => {
  const formatLabel = (label: ViewType) => {
    if (label === 'CONSTRUCTION_HELP') return 'Help & Q&A';
    if (label === 'CONSTRUCTION_GUIDANCE') return 'Guidance';
    if (label === 'PROFILE') return 'Profile';
    return label.charAt(0) + label.slice(1).replace(/_/g, ' ').toLowerCase();
  };

  return (
    <li
      className={`flex items-center p-2.5 lg:p-3 cursor-pointer rounded-lg transition-colors duration-200 touch-manipulation ${
        isActive ? 'bg-gray-700 text-white' : 'text-gray-400 hover:bg-gray-800 hover:text-white active:bg-gray-800'
      }`}
      onClick={onClick}
    >
      <Icon className="w-5 h-5 lg:w-6 lg:h-6 mr-2 lg:mr-3 flex-shrink-0" />
      <span className="font-medium text-sm lg:text-base">{formatLabel(label)}</span>
    </li>
  );
};


const Sidebar: React.FC<SidebarProps> = ({ activeView, setActiveView }) => {
  const { user } = useAuth();
  const disableAuth = import.meta.env.VITE_DISABLE_AUTH === 'true';
  
  const navItems: { label: ViewType; icon: React.ElementType }[] = [
    { label: 'DASHBOARD', icon: IconDashboard },
    { label: 'PROJECTS', icon: IconProjects },
    { label: 'CONTRACTORS', icon: IconContractors },
    { label: 'TASKS', icon: IconTasks },
    { label: 'MATERIALS', icon: IconMaterials },
    { label: 'CONSTRUCTION_HELP', icon: IconConstructionHelp },
    { label: 'CONSTRUCTION_GUIDANCE', icon: IconConstructionGuidance },
    { label: 'REGULATORY', icon: IconRegulatory },
    { label: 'REPORTS', icon: IconReports },
    { label: 'PROFILE', icon: IconProfile },
  ];

  return (
    <aside className="w-64 h-full bg-[#161B22] p-4 flex flex-col border-r border-gray-700 overflow-y-auto">
      <div className="flex items-center mb-6 lg:mb-8">
        <span className="text-xl lg:text-2xl font-bold text-white">🏗️ MABA</span>
      </div>
      <nav className="flex-1 overflow-y-auto">
        <ul className="space-y-1 lg:space-y-2">
          {navItems.map((item) => (
            <NavItem
              key={item.label}
              icon={item.icon}
              label={item.label}
              isActive={activeView === item.label}
              onClick={() => setActiveView(item.label)}
            />
          ))}
        </ul>
      </nav>
      <div className="mt-auto pt-4 border-t border-gray-700">
        {(user || disableAuth) && (
          <div className="p-3 lg:p-4 bg-gray-800 rounded-lg mb-2">
            {disableAuth ? (
              <div className="text-center">
                <p className="text-xs text-yellow-400 mb-1">⚠️ Auth Disabled (Dev Mode)</p>
                <p className="text-xs text-gray-400">Testing Mode</p>
              </div>
            ) : user ? (
              <div className="flex items-center space-x-2 lg:space-x-3">
                <div className="w-8 h-8 lg:w-10 lg:h-10 rounded-full bg-gray-700 flex items-center justify-center overflow-hidden flex-shrink-0">
                  {user.picture ? (
                    <img src={user.picture} alt={user.name} className="w-full h-full object-cover" />
                  ) : (
                    <span className="text-sm lg:text-lg text-gray-400">
                      {user.name.charAt(0).toUpperCase()}
                    </span>
                  )}
                </div>
                <div className="flex-1 min-w-0">
                  <p className="text-xs lg:text-sm font-medium text-white truncate">{user.name}</p>
                  <p className="text-xs text-gray-400 truncate">{user.email}</p>
                </div>
              </div>
            ) : null}
          </div>
        )}
        <div className="p-3 lg:p-4 bg-gray-800 rounded-lg text-center">
          <p className="text-xs lg:text-sm text-gray-400">Grand Lake Residence</p>
          <div className="w-full bg-gray-700 rounded-full h-2 lg:h-2.5 mt-2">
            <div className="bg-blue-600 h-2 lg:h-2.5 rounded-full" style={{width: '45%'}}></div>
          </div>
          <p className="text-xs text-gray-500 mt-1">Project Completion: 45%</p>
        </div>
      </div>
    </aside>
  );
};

export default Sidebar;
