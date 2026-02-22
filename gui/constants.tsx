
import type { Permit, Alert, Contractor, Bid, GanttTask, Resource, DailyTask } from './types';

export const IconDashboard = (props: React.SVGProps<SVGSVGElement>) => (
  <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" {...props}><rect width="7" height="9" x="3" y="3" rx="1" /><rect width="7" height="5" x="14" y="3" rx="1" /><rect width="7" height="9" x="14" y="12" rx="1" /><rect width="7" height="5" x="3" y="16" rx="1" /></svg>
);
export const IconProjects = (props: React.SVGProps<SVGSVGElement>) => (
  <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" {...props}><path d="M14.5 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7.5L14.5 2z" /><polyline points="14 2 14 8 20 8" /><line x1="16" y1="13" x2="8" y2="13" /><line x1="16" y1="17" x2="8" y2="17" /><line x1="10" y1="9" x2="8" y2="9" /></svg>
);
export const IconContractors = (props: React.SVGProps<SVGSVGElement>) => (
  <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" {...props}><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2" /><circle cx="9" cy="7" r="4" /><path d="M22 21v-2a4 4 0 0 0-3-3.87" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /></svg>
);
export const IconTasks = (props: React.SVGProps<SVGSVGElement>) => (
  <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" {...props}><path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z" /><path d="M14 2v4a2 2 0 0 0 2 2h4" /><path d="m9 15.5 2 2 4-4" /></svg>
);
export const IconReports = (props: React.SVGProps<SVGSVGElement>) => (
  <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" {...props}><path d="M14.5 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7.5L14.5 2z" /><polyline points="14 2 14 8 20 8" /><path d="M12 18v-6" /><path d="M9 18v-3" /><path d="M15 18v-1" /></svg>
);
export const IconRegulatory = (props: React.SVGProps<SVGSVGElement>) => (
  <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" {...props}><path d="m12 15 2 3h-4l2-3z" /><path d="M12 6V3" /><path d="M19.07 4.93 17 7" /><path d="M4.93 4.93 7 7" /><path d="M12 21a9 9 0 0 0 4.95-16.82l.45.89" /><path d="M3 12h3" /><path d="M21 12h-3" /><path d="M12 18a6 6 0 0 0 3.5-10.65" /></svg>
);
export const IconChevronRight = (props: React.SVGProps<SVGSVGElement>) => (
  <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" {...props}><path d="m9 18 6-6-6-6" /></svg>
);
export const IconMaterials = (props: React.SVGProps<SVGSVGElement>) => (
  <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" {...props}><rect width="7" height="7" x="3" y="3" rx="1" /><rect width="7" height="7" x="14" y="3" rx="1" /><rect width="7" height="7" x="14" y="14" rx="1" /><rect width="7" height="7" x="3" y="14" rx="1" /></svg>
);
export const IconConstructionHelp = (props: React.SVGProps<SVGSVGElement>) => (
  <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" {...props}><circle cx="12" cy="12" r="10" /><path d="M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3" /><path d="M12 17h.01" /></svg>
);
export const IconConstructionGuidance = (props: React.SVGProps<SVGSVGElement>) => (
  <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" {...props}><path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z" /><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z" /></svg>
);
export const IconProfile = (props: React.SVGProps<SVGSVGElement>) => (
  <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" {...props}><path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2" /><circle cx="12" cy="7" r="4" /></svg>
);

export const mockPermits: Permit[] = [
  { name: 'Building Permit (Residential)', status: 'Approved', authority: 'Elesias', dueDate: '2024-07-15' },
  { name: 'Pending Review', status: 'Pending', authority: 'Pending', dueDate: '2024-06-15' },
  { name: 'Electrical Permit', status: 'Pending', authority: 'Eleotais', dueDate: '2024-06-18' },
  { name: 'Plumbing Duct Documents', status: 'Rejected', authority: 'Denied', dueDate: '2024-06-26' },
  { name: 'Zoning Variance (Height)', status: 'Rejected', authority: 'Inspection Scheduled', dueDate: '2024-06-28' },
  { name: 'Septic System Install BOQ', status: 'Pending', authority: 'Pending', dueDate: '2024-06-05' },
];

export const mockAlerts: Alert[] = [
    { title: 'Action Required: Zoning Variance', details: 'Non-Compliance Deadline: 2024-06-28' },
    { title: 'Action Required:', details: 'Non-Compliance:2024-06-30' },
];

export const mockContractors: Contractor[] = [
  { id: 1, name: 'Prime Builders', specialty: 'General Contractor, Residential', rating: 4.8, reviews: 102, avatar: 'https://picsum.photos/seed/1/40/40' },
  { id: 2, name: 'ConstructCo', specialty: 'Foundation & Concrete', rating: 4.9, reviews: 88, avatar: 'https://picsum.photos/seed/2/40/40' },
  { id: 3, name: 'Framing & Masonry', specialty: 'Structural Specialists', rating: 4.7, reviews: 131, avatar: 'https://picsum.photos/seed/3/40/40' },
  { id: 4, name: 'Electrical & Plumbing Pros', specialty: 'MEP Services', rating: 4.9, reviews: 204, avatar: 'https://picsum.photos/seed/4/40/40' },
  { id: 5, name: 'Synergistic Prime Bld.', specialty: 'Commercial & Residential', rating: 4.6, reviews: 59, avatar: 'https://picsum.photos/seed/5/40/40' },
];

export const mockBids: Bid[] = [
    { contractorId: 1, contractorName: 'Prime Builders', amount: 468000, duration: '12 weeks', status: 'Assigned' },
    { contractorId: 2, contractorName: 'ConstructCo', amount: 472000, duration: '14 weeks', status: 'Submitted' },
    { contractorId: 2, contractorName: 'ConstructCo', amount: 460000, duration: '13 weeks', status: 'Pending Review' },
    { contractorId: 1, contractorName: 'Prime Builders', amount: 468000, duration: '12 weeks', status: 'Accepted' },
];

export const mockGanttTasks: GanttTask[] = [
    { id: '1', name: 'Foundation', start: 1, end: 4, color: 'bg-blue-500' },
    { id: '2', name: 'Framing', start: 4, end: 8, color: 'bg-green-500' },
    { id: '3', name: 'Roofing', start: 8, end: 11, color: 'bg-green-500' },
    { id: '4', name: 'Plumbing Rough-in', start: 6, end: 10, color: 'bg-yellow-500' },
    { id: '5', name: 'Electrical', start: 7, end: 11, color: 'bg-yellow-500' },
    { id: '6', name: 'Insulation', start: 11, end: 13, color: 'bg-green-500' },
    { id: '7', name: 'Drywall', start: 13, end: 16, color: 'bg-green-500' },
    { id: '8', name: 'Painting', start: 16, end: 18, color: 'bg-green-500' },
    { id: '9', name: 'Flooring', start: 17, end: 20, color: 'bg-blue-500' },
];

export const mockResources: Resource[] = [
    { name: 'Prime Builders', role: 'General Contractor', avatar: 'https://picsum.photos/seed/1/40/40' },
    { name: 'Foundations & Framing', role: 'Subcontractor', avatar: 'https://picsum.photos/seed/2/40/40' },
    { name: 'AquaTech Plumbing', role: 'Subcontractor', avatar: 'https://picsum.photos/seed/4/40/40' },
];

export const mockDailyTasks: DailyTask[] = [
    { id: 1, description: 'Foundation Pour - Sector A', status: 'Complete' },
    { id: 2, description: 'Inspect Rebar Install - Wall 1', status: 'Photo Uploaded' },
    { id: 3, description: 'Inspect Rebar Install Delivery', status: 'Pending' },
    { id: 4, description: 'Receive Drywall Delivery', status: 'Pending' },
];
