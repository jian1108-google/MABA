
export type ViewType = 'DASHBOARD' | 'PROJECTS' | 'CONTRACTORS' | 'TASKS' | 'MATERIALS' | 'CONSTRUCTION_HELP' | 'CONSTRUCTION_GUIDANCE' | 'REPORTS' | 'REGULATORY' | 'PROFILE';

export interface Permit {
  name: string;
  status: 'Approved' | 'Pending' | 'Rejected';
  authority: string;
  dueDate: string;
}

export interface Alert {
  title: string;
  details: string;
}

export interface Contractor {
  id: number;
  name: string;
  specialty: string;
  rating: number;
  reviews: number;
  avatar: string;
}

export interface Bid {
  contractorId: number;
  contractorName: string;
  amount: number;
  duration: string;
  status: 'Accepted' | 'Pending Review' | 'Submitted' | 'Assigned';
}

export interface GanttTask {
  id: string;
  name: string;
  start: number; // Day number
  end: number; // Day number
  color: string;
}

export interface Resource {
  name: string;
  role: string;
  avatar: string;
}

export interface DailyTask {
  id: number;
  description: string;
  status: 'Complete' | 'Pending' | 'Photo Uploaded';
}
