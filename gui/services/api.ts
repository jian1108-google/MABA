import axios from 'axios';

// API Configuration
const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8001';

// Log API URL for debugging (especially useful for mobile)
if (import.meta.env.DEV) {
  console.log('🔗 API Base URL:', API_BASE_URL);
}

// Create axios instance
const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 60000, // Increased to 60 seconds for contractor searches (large files)
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor
api.interceptors.request.use(
  (config) => {
    // Add auth token if available
    const token = localStorage.getItem('auth_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    // Only log in development mode to reduce console overhead
    if (import.meta.env.DEV) {
      console.log(`🚀 API Request: ${config.method?.toUpperCase()} ${config.url}`);
    }
    return config;
  },
  (error) => {
    // Always log errors
    console.error('❌ API Request Error:', error);
    return Promise.reject(error);
  }
);

// Response interceptor
api.interceptors.response.use(
  (response) => {
    // Only log in development mode to reduce console overhead
    if (import.meta.env.DEV) {
      console.log(`✅ API Response: ${response.status} ${response.config.url}`);
    }
    return response;
  },
  (error) => {
    // Always log errors - especially important for mobile debugging
    const errorDetails = {
      message: error.message,
      response: error.response?.data,
      status: error.response?.status,
      url: error.config?.url,
      baseURL: error.config?.baseURL
    };
    console.error('❌ API Response Error:', errorDetails);
    
    // Log full error for debugging on mobile
    if (import.meta.env.DEV) {
      console.error('Full error:', error);
    }
    
    return Promise.reject(error);
  }
);

// API Service Functions
export const apiService = {
  // Health Check
  async healthCheck() {
    const response = await api.get('/health');
    return response.data;
  },

  // Dashboard API
  async getDashboardOverview() {
    const response = await api.get('/api/dashboard/overview');
    return response.data;
  },

  async getDashboardProjectTimeline() {
    const response = await api.get('/api/dashboard/project-timeline');
    return response.data;
  },

  async getRiskAssessment() {
    const response = await api.get('/api/dashboard/risk-assessment');
    return response.data;
  },

  async getBudgetSummary() {
    const response = await api.get('/api/dashboard/budget-summary');
    return response.data;
  },

  // Regulatory API
  async getPermits() {
    const response = await api.get('/api/regulatory/permits');
    return response.data;
  },

  async getComplianceStatus() {
    const response = await api.get('/api/regulatory/compliance-status');
    return response.data;
  },

  async getTownshipRequirements(townshipName: string, projectType: string) {
    const response = await api.get('/api/regulatory/township/requirements', {
      params: { township_name: townshipName, project_type: projectType }
    });
    return response.data;
  },

  async submitPermit(permitData: any) {
    const response = await api.post('/api/regulatory/township/submit-permit', permitData);
    return response.data;
  },

  async scheduleInspection(inspectionData: any) {
    const response = await api.post('/api/regulatory/township/schedule-inspection', inspectionData);
    return response.data;
  },

  // Contractor Intelligence API
  async searchContractors(searchData: {
    state: string;
    contractor_type: string;
    location: string;
    radius: number;
  }) {
    const response = await api.post('/api/contractor-intelligence/search', searchData);
    return response.data;
  },

  async getTopContractors(category: string) {
    const response = await api.post('/api/contractor-intelligence/top-contractors', {
      state: 'New Jersey',
      location: 'Newark, NJ',
      categories: [category]
    });
    return response.data;
  },

  async analyzeContractor(contractorId: string) {
    const response = await api.post('/api/contractor-intelligence/ai-analysis', { contractor_id: contractorId });
    return response.data;
  },

  async analyzeReviews(contractorId: string) {
    const response = await api.post('/api/contractor-intelligence/analyze-reviews', { 
      contractor_id: contractorId,
      review_source: 'all'
    });
    return response.data;
  },

  async getReviews(contractorId: string, limit: number = 20, offset: number = 0) {
    const response = await api.post('/api/contractor-intelligence/reviews', {
      contractor_id: contractorId,
      limit,
      offset
    });
    return response.data;
  },

  async verifyLicense(contractorId: string) {
    const response = await api.post('/api/contractor-intelligence/verify-license', { 
      contractor_id: contractorId,
      state: 'New Jersey'
    });
    return response.data;
  },

  // Material Intelligence API
  async searchMaterials(searchData: {
    category?: string;
    keywords?: string[];
    location: string;
    budget_range?: { min: number; max: number };
  }) {
    const response = await api.post('/api/material-intelligence/search', searchData);
    return response.data;
  },

  async getMaterialRecommendations(materialType: string, location: string) {
    const response = await api.post('/api/material-intelligence/recommendations', { 
      material_type: materialType, 
      location 
    });
    return response.data;
  },

  async getSuppliers() {
    const response = await api.get('/api/material-intelligence/suppliers');
    return response.data;
  },

  async comparePrices(compareData: {
    material_ids: string[];
    location: string;
    quantity: number;
  }) {
    const response = await api.post('/api/material-intelligence/compare-prices', compareData);
    return response.data;
  },

  async optimizeCosts(optimizeData: {
    materials: any[];
    location: string;
    budget: number;
  }) {
    const response = await api.post('/api/material-intelligence/optimize-costs', optimizeData);
    return response.data;
  },

  // Construction Help API
  async askQuestion(questionData: {
    user_id: string;
    title: string;
    description: string;
    category: string;
    priority: string;
    location: string;
    project_type: string;
  }) {
    const response = await api.post('/api/construction-help/ask-question', questionData);
    return response.data;
  },

  async askQuestionWithImages(formData: FormData) {
    const response = await api.post('/api/construction-help/ask-question-with-images', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    return response.data;
  },

  async getRecentQuestions() {
    const response = await api.get('/api/construction-help/recent-questions');
    return response.data;
  },

  async findExperts(expertData: {
    question_id: string;
    expert_type: string;
    location: string;
    max_distance: number;
  }) {
    const response = await api.post('/api/construction-help/find-experts', expertData);
    return response.data;
  },

  async getExpertNetwork() {
    const response = await api.get('/api/construction-help/expert-network');
    return response.data;
  },

  // Construction Guidance API
  async getConstructionPhases(houseSize: string, projectType: string) {
    const response = await api.get('/api/construction/phases', {
      params: { house_size: houseSize, project_type: projectType }
    });
    return response.data;
  },

  async getPhaseDetails(phaseId: string) {
    const response = await api.get(`/api/construction/phases/${phaseId}`);
    return response.data;
  },

  async calculateMaterials(calcData: {
    material_type: string;
    dimensions: {
      length: number;
      width: number;
      depth: number;
    };
  }) {
    const response = await api.post('/api/construction/materials/calculate', calcData);
    return response.data;
  },

  async getToolRecommendations(skillLevel: string, projectType: string) {
    const response = await api.get('/api/construction/tools/recommendations', {
      params: { skill_level: skillLevel, project_type: projectType }
    });
    return response.data;
  },

  async getSafetyProtocols(phase: string) {
    const response = await api.get('/api/construction/safety/protocols', {
      params: { phase }
    });
    return response.data;
  },

  async getCustomPlan(planData: {
    project_type: string;
    house_size: string;
    location: string;
    budget: number;
    timeline: string;
  }) {
    const response = await api.post('/api/construction/custom-plan', planData);
    return response.data;
  },

  // Projects API
  async getProjects() {
    const response = await api.get('/api/projects/projects');
    return response.data;
  },

  async createProject(projectData: {
    name: string;
    start_date: string;
    end_date: string;
    budget: number;
    project_type: string;
  }) {
    const response = await api.post('/api/projects/projects', projectData);
    return response.data;
  },

  async getProjectTimeline(projectId: string, projectType: string = 'residential', startDate?: string) {
    const params = new URLSearchParams({
      project_id: projectId,
      project_type: projectType
    });
    if (startDate) {
      params.append('start_date', startDate);
    }
    const response = await api.get(`/api/projects/timeline?${params.toString()}`);
    return response.data;
  },

  async getProjectBreakdown(projectType: string) {
    const response = await api.post('/api/projects/breakdown', { project_type: projectType });
    return response.data;
  },

  // Authentication API
  async login(email: string, password: string) {
    const formData = new URLSearchParams();
    formData.append('username', email); // OAuth2PasswordRequestForm uses 'username'
    formData.append('password', password);
    const response = await api.post('/api/auth/login', formData, {
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' }
    });
    return response.data;
  },

  async signup(email: string, name: string, password: string) {
    const response = await api.post('/api/auth/signup', {
      email,
      name,
      password
    });
    return response.data;
  },

  async googleAuth(token: string) {
    const response = await api.post('/api/auth/google', { token });
    return response.data;
  },

  async getCurrentUser() {
    const response = await api.get('/api/auth/me');
    return response.data;
  },

  async updateProfile(name?: string, picture?: string) {
    const response = await api.put('/api/auth/profile', { name, picture });
    return response.data;
  },

  async verifyToken(token: string) {
    const response = await api.get('/api/auth/verify', {
      headers: { Authorization: `Bearer ${token}` }
    });
    return response.data;
  },
};

export default apiService;

