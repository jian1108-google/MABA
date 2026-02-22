
import React, { useState, useEffect } from 'react';
import { mockContractors, mockBids } from '../constants';
import type { Contractor, Bid } from '../types';
import { apiService } from '../services/api';

const Card: React.FC<{children: React.ReactNode, className?: string}> = ({ children, className }) => (
  <div className={`bg-[#161B22] border border-gray-700 rounded-lg ${className}`}>
    {children}
  </div>
);

const StatusBadge: React.FC<{ status: Bid['status'] }> = ({ status }) => {
  const colors = {
    Assigned: 'bg-blue-800 text-blue-300',
    Accepted: 'bg-green-800 text-green-300',
    'Pending Review': 'bg-yellow-800 text-yellow-300',
    Submitted: 'bg-gray-700 text-gray-300'
  };
  return <span className={`px-3 py-1 text-xs font-medium rounded-full ${colors[status]}`}>{status}</span>;
};

const Contractors: React.FC = () => {
    const [contractors, setContractors] = useState<Contractor[]>(mockContractors);
    
    // Debug: Log when contractors state changes
    useEffect(() => {
        console.log('Contractors state updated:', contractors.length, contractors);
    }, [contractors]);
    const [bids, setBids] = useState<Bid[]>(mockBids);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState<string | null>(null);
    const [activeCategory, setActiveCategory] = useState<string>('all');
    const [selectedContractor, setSelectedContractor] = useState<any | null>(null);
    const [contractorDetails, setContractorDetails] = useState<any | null>(null);
    const [loadingDetails, setLoadingDetails] = useState(false);
    const [searchState, setSearchState] = useState<string>('New Jersey');
    const [searchCity, setSearchCity] = useState<string>('');
    const [searchZip, setSearchZip] = useState<string>('');
    const [searchRadius, setSearchRadius] = useState<number>(50);
    const [searchContractorType, setSearchContractorType] = useState<string>('all');
    const [useLocationSearch, setUseLocationSearch] = useState<boolean>(false);
    const [searchPerformed, setSearchPerformed] = useState<boolean>(false);
    
    // US States list
    const usStates = [
        'Alabama', 'Alaska', 'Arizona', 'Arkansas', 'California', 'Colorado', 'Connecticut', 'Delaware',
        'Florida', 'Georgia', 'Hawaii', 'Idaho', 'Illinois', 'Indiana', 'Iowa', 'Kansas', 'Kentucky',
        'Louisiana', 'Maine', 'Maryland', 'Massachusetts', 'Michigan', 'Minnesota', 'Mississippi',
        'Missouri', 'Montana', 'Nebraska', 'Nevada', 'New Hampshire', 'New Jersey', 'New Mexico',
        'New York', 'North Carolina', 'North Dakota', 'Ohio', 'Oklahoma', 'Oregon', 'Pennsylvania',
        'Rhode Island', 'South Carolina', 'South Dakota', 'Tennessee', 'Texas', 'Utah', 'Vermont',
        'Virginia', 'Washington', 'West Virginia', 'Wisconsin', 'Wyoming'
    ];
    
    const contractorCategories = [
        { id: 'all', name: 'All Contractors', type: 'all' },
        { id: 'general', name: 'General Contractors', type: 'General Contractor' },
        { id: 'electrical', name: 'Electrical', type: 'Electrical Contractor' },
        { id: 'plumbing', name: 'Plumbing', type: 'Plumbing Contractor' },
        { id: 'hvac', name: 'HVAC', type: 'HVAC Contractor' },
        { id: 'roofing', name: 'Roofing', type: 'Roofing Contractor' },
        { id: 'foundation', name: 'Foundation', type: 'Foundation Contractor' },
        { id: 'framing', name: 'Framing', type: 'Framing Contractor' }
    ];

    useEffect(() => {
        // Skip automatic fetch if a manual search was just performed
        if (searchPerformed) {
            console.log('Skipping useEffect - manual search was performed');
            return;
        }
        
        console.log('useEffect triggered - fetching contractors', { activeCategory, useLocationSearch, searchPerformed });
        
        const fetchContractorsData = async () => {
            try {
                setLoading(true);
                
                // Determine contractor type to use - prioritize search form selection over category tab
                let categoryType = 'all';
                if (useLocationSearch && searchContractorType !== 'all') {
                    const searchCategory = contractorCategories.find(cat => cat.id === searchContractorType);
                    categoryType = searchCategory?.type || 'all';
                } else {
                    const selectedCategory = contractorCategories.find(cat => cat.id === activeCategory);
                    categoryType = selectedCategory?.type || 'all';
                }
                
                // Determine location to use
                let location = 'Newark, NJ';
                let radius = 25;
                let state = 'New Jersey';
                
                if (useLocationSearch) {
                    state = searchState;
                    radius = searchRadius;
                    if (searchCity && searchZip) {
                        location = `${searchCity}, ${searchZip}`;
                    } else if (searchCity) {
                        location = searchCity;
                    } else if (searchZip) {
                        location = searchZip;
                    }
                }
                
                if (categoryType === 'all') {
                    // Fetch top contractors for residential projects (all types)
                    const topContractors = await apiService.getTopContractors('residential');
                    if (topContractors.success && topContractors.data && topContractors.data.top_contractors) {
                        const contractorsData = topContractors.data.top_contractors['residential'] || [];
                        const mappedContractors = contractorsData.map((c: any, index: number) => ({
                            id: index + 1,
                            name: c.name,
                            specialty: 'Residential Contractor',
                            rating: c.rating,
                            reviews: c.total_reviews,
                            avatar: `https://picsum.photos/seed/${c.contractor_id}/40/40`
                        }));
                        setContractors(mappedContractors.length > 0 ? mappedContractors : mockContractors);
                    } else {
                        setContractors(mockContractors);
                    }
                } else {
                    // Search contractors by specific type
                    const searchData = await apiService.searchContractors({
                        state: state,
                        contractor_type: categoryType,
                        location: location,
                        radius: radius
                    });
                    
                    if (searchData.success && searchData.data && searchData.data.contractors) {
                        const mappedContractors = searchData.data.contractors.map((c: any, index: number) => ({
                            id: index + 1,
                            name: c.name,
                            specialty: c.specialty || c.license_type || categoryType,
                            rating: c.rating || 0,
                            reviews: c.total_reviews || 0,
                            avatar: `https://picsum.photos/seed/${c.contractor_id || index}/40/40`,
                            // PRESERVE REAL DATA from files
                            phone: c.phone || '',
                            email: c.email || '',
                            address: c.address || '',
                            license_number: c.license_number || '',
                            license_status: c.insurance_status || c.license_status || '',
                            contractor_id: c.contractor_id || '',
                            data_source: c.data_source || '',
                            zipcode: c.zipcode || '',
                            city: c.city || '',
                            state: c.state || ''
                        }));
                        console.log('Sample contractor with real data:', mappedContractors[0]);
                        setContractors(mappedContractors.length > 0 ? mappedContractors : mockContractors);
                    } else {
                        // Generate mock contractors for the category
                        const categoryMockContractors = mockContractors.map((c, index) => ({
                            ...c,
                            id: index + 1,
                            specialty: categoryType,
                            name: `${categoryType} ${index + 1}`
                        }));
                        setContractors(categoryMockContractors);
                    }
                }
                
            } catch (err) {
                console.error('Error fetching contractors data:', err);
                // Fall back to mock data
                const selectedCategory = contractorCategories.find(cat => cat.id === activeCategory);
                const categoryType = selectedCategory?.type || 'all';
                const categoryMockContractors = mockContractors.map((c, index) => ({
                    ...c,
                    id: index + 1,
                    specialty: categoryType === 'all' ? c.specialty : categoryType,
                    name: categoryType === 'all' ? c.name : `${categoryType} ${index + 1}`
                }));
                setContractors(categoryMockContractors);
            } finally {
                setLoading(false);
            }
        };

        fetchContractorsData();
    }, [activeCategory, useLocationSearch, searchState, searchCity, searchZip, searchRadius, searchContractorType, searchPerformed]);

    const handleSelectBid = (contractorId: number) => {
        setBids(currentBids => 
            currentBids.map(bid => 
                bid.contractorId === contractorId && bid.status === 'Pending Review'
                ? { ...bid, status: 'Accepted' }
                : bid
            )
        );
    };

    const handleViewContractor = async (contractor: any) => {
        setSelectedContractor(contractor);
        setLoadingDetails(true);
        
        // First, set the real data from the contractor object
        const realData = {
            name: contractor.name || '',
            phone: contractor.phone || '',
            email: contractor.email || '',
            address: contractor.address || '',
            license_number: contractor.license_number || '',
            license_status: contractor.license_status || contractor.insurance_status || '',
            specialty: contractor.specialty || '',
            rating: contractor.rating || 0,
            reviews: contractor.reviews || contractor.total_reviews || 0,
            zipcode: contractor.zipcode || '',
            city: contractor.city || '',
            state: contractor.state || '',
            county: contractor.county || '',
            issue_date: contractor.issue_date || '',
            expiration_date: contractor.expiration_date || '',
            data_source: contractor.data_source || ''
        };
        
        try {
            // Fetch contractor analysis (if contractor_id is available)
            let analysisData = { success: false, data: null };
            let reviewData = { success: false, data: null };
            let individualReviewsData = { success: false, data: null };
            let licenseData = { success: false, data: null };
            
            // Only fetch additional data if we have a contractor_id AND license_number
            // Use the real license_number from the contractor object for verification
            if (contractor.contractor_id && contractor.license_number) {
                try {
                    analysisData = await apiService.analyzeContractor(contractor.contractor_id);
                } catch (e) {
                    console.warn('Analysis fetch failed:', e);
                }
                
                try {
                    reviewData = await apiService.analyzeReviews(contractor.contractor_id);
                } catch (e) {
                    console.warn('Review analysis fetch failed:', e);
                }
                
                try {
                    individualReviewsData = await apiService.getReviews(contractor.contractor_id);
                } catch (e) {
                    console.warn('Individual reviews fetch failed:', e);
                }
                
                // Try to verify license using the REAL license_number from files
                try {
                    // Note: The API might need contractor_id, but we have the real license_number
                    // If the API supports it, we could pass license_number directly
                    licenseData = await apiService.verifyLicense(contractor.contractor_id);
                    console.log('License verification response:', licenseData);
                } catch (e) {
                    console.warn('License verification failed:', e);
                }
            } else {
                console.log('Skipping API calls - using real data from files:', {
                    has_contractor_id: !!contractor.contractor_id,
                    has_license_number: !!contractor.license_number,
                    license_number: contractor.license_number
                });
            }
            
            setContractorDetails({
                ...realData, // Include all real data first
                analysis: analysisData.success ? analysisData.data : null,
                reviews: reviewData.success ? reviewData.data : null,
                individualReviews: individualReviewsData.success ? individualReviewsData.data : null,
                license: licenseData.success ? licenseData.data : null
            });
        } catch (err) {
            console.error('Error fetching contractor details:', err);
            // Use mock data if API fails
            setContractorDetails({
                analysis: {
                    contractor_id: contractor.id.toString(),
                    ai_score: 88,
                    risk_level: 'Low',
                    quality_score: 92,
                    reliability_score: 85,
                    value_score: 78,
                    analysis_summary: 'This contractor shows strong performance indicators with excellent quality ratings and good customer feedback.',
                    strengths: [
                        'High customer satisfaction ratings',
                        'Extensive experience in the field',
                        'Proper licensing and insurance',
                        'Good communication with clients'
                    ],
                    areas_for_improvement: [
                        'Pricing could be more competitive',
                        'Response time could be faster'
                    ],
                    recommendation: 'Recommended - Good choice for quality-focused projects'
                },
                reviews: {
                    contractor_id: contractor.id.toString(),
                    total_reviews_analyzed: contractor.reviews,
                    sentiment_analysis: {
                        positive: 78,
                        neutral: 15,
                        negative: 7
                    },
                    key_themes: {
                        quality: { mentions: 45, sentiment: 'positive' },
                        timeliness: { mentions: 32, sentiment: 'positive' },
                        communication: { mentions: 28, sentiment: 'positive' },
                        pricing: { mentions: 23, sentiment: 'neutral' }
                    },
                    ai_insights: [
                        'Customers consistently praise work quality and professionalism',
                        'Timely project completion is a strong point',
                        'Communication is clear and responsive',
                        'Pricing is perceived as fair but not the lowest'
                    ]
                },
                license: {
                    contractor_id: contractor.id.toString(),
                    license_number: 'NJ123456789',
                    license_status: 'Active',
                    license_type: contractor.specialty,
                    expiration_date: '2025-12-31',
                    insurance_status: 'Current',
                    bond_status: 'Active',
                    violations: 0,
                    complaints: 0,
                    verified: true
                },
                address: '123 Main St, Newark, NJ 07102',
                phone: '(973) 555-0123',
                email: 'info@premierconstruction.com',
                past_projects: [
                    { name: 'Residential Home - Maple Street', year: 2023, value: 250000, status: 'Completed' },
                    { name: 'Commercial Building - Oak Avenue', year: 2022, value: 500000, status: 'Completed' },
                    { name: 'Home Renovation - Pine Road', year: 2024, value: 150000, status: 'In Progress' }
                ],
                individualReviews: {
                    contractor_id: contractor.id.toString(),
                    reviews: [
                        {
                            review_id: 'rev_001',
                            reviewer_name: 'John Smith',
                            rating: 5,
                            review_text: 'Excellent work! The contractor was professional, timely, and the quality exceeded our expectations. Highly recommend!',
                            date: '2024-01-10',
                            source: 'Google',
                            verified: true,
                            helpful_count: 12
                        },
                        {
                            review_id: 'rev_002',
                            reviewer_name: 'Sarah Johnson',
                            rating: 5,
                            review_text: 'Outstanding service from start to finish. They completed the project on time and within budget. Very clean work and great communication throughout.',
                            date: '2024-01-05',
                            source: 'Yelp',
                            verified: true,
                            helpful_count: 8
                        },
                        {
                            review_id: 'rev_003',
                            reviewer_name: 'Mike Davis',
                            rating: 4,
                            review_text: 'Good quality work and professional team. The project was completed as promised. Minor delays but overall satisfied with the results.',
                            date: '2023-12-28',
                            source: "Angie's List",
                            verified: true,
                            helpful_count: 5
                        },
                        {
                            review_id: 'rev_004',
                            reviewer_name: 'Emily Chen',
                            rating: 5,
                            review_text: "Best contractor we've worked with! They were responsive, skilled, and went above and beyond. The attention to detail was impressive.",
                            date: '2023-12-20',
                            source: 'Google',
                            verified: true,
                            helpful_count: 15
                        }
                    ],
                    total_reviews: 8
                }
            });
        } finally {
            setLoadingDetails(false);
        }
    };

    if (loading) {
        console.log('Component is in loading state, showing spinner');
        return (
            <div className="p-8 flex items-center justify-center h-screen">
                <div className="text-center">
                    <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-blue-500 mx-auto mb-4"></div>
                    <p className="text-gray-400">Loading contractors data...</p>
                </div>
            </div>
        );
    }
    
    console.log('Component rendering with contractors:', contractors.length, 'loading:', loading);


    const handleLocationSearch = async () => {
        if (searchCity || searchZip) {
            setLoading(true);
            setError(null);
            setUseLocationSearch(true);
            setSearchPerformed(true);
            
            try {
                // Determine contractor type
                let categoryType = 'all';
                if (searchContractorType !== 'all') {
                    const searchCategory = contractorCategories.find(cat => cat.id === searchContractorType);
                    categoryType = searchCategory?.type || 'all';
                }
                
                // Build location string
                let location = 'Newark, NJ';
                if (searchCity && searchZip) {
                    location = `${searchCity}, ${searchZip}`;
                } else if (searchCity) {
                    location = searchCity;
                } else if (searchZip) {
                    location = searchZip;
                }
                
                if (categoryType === 'all') {
                    // For "all" type, still do a location-based search but with a generic type
                    // We'll search for "General Contractor" as a fallback
                    const searchData = await apiService.searchContractors({
                        state: searchState,
                        contractor_type: 'General Contractor',
                        location: location,
                        radius: searchRadius
                    });
                    
                    console.log('Search response (all):', searchData);
                    console.log('Checking conditions (all):', {
                        success: searchData.success,
                        hasData: !!searchData.data,
                        hasContractors: !!(searchData.data && searchData.data.contractors),
                        contractorsLength: searchData.data?.contractors?.length
                    });
                    
                    if (searchData.success && searchData.data && searchData.data.contractors && Array.isArray(searchData.data.contractors)) {
                        const mappedContractors = searchData.data.contractors.map((c: any, index: number) => ({
                            id: index + 1,
                            name: c.name || `Contractor ${index + 1}`,
                            specialty: c.specialty || c.license_type || 'General Contractor',
                            rating: c.rating || 0,
                            reviews: c.total_reviews || 0,
                            avatar: `https://picsum.photos/seed/${c.contractor_id || index}/40/40`,
                            // PRESERVE REAL DATA from files
                            phone: c.phone || '',
                            email: c.email || '',
                            address: c.address || '',
                            license_number: c.license_number || '',
                            license_status: c.insurance_status || c.license_status || '',
                            contractor_id: c.contractor_id || '',
                            data_source: c.data_source || ''
                        }));
                        console.log('Mapped contractors (all):', mappedContractors);
                        console.log('Setting contractors (all), count:', mappedContractors.length);
                        setContractors(mappedContractors);
                        setLoading(false);
                    } else {
                        // Fallback to top contractors if search fails
                        const topContractors = await apiService.getTopContractors('residential');
                        if (topContractors.success && topContractors.data && topContractors.data.top_contractors) {
                            const contractorsData = topContractors.data.top_contractors['residential'] || [];
                            const mappedContractors = contractorsData.map((c: any, index: number) => ({
                                id: index + 1,
                                name: c.name,
                                specialty: 'Residential Contractor',
                                rating: c.rating,
                                reviews: c.total_reviews,
                                avatar: `https://picsum.photos/seed/${c.contractor_id}/40/40`
                            }));
                            setContractors(mappedContractors.length > 0 ? mappedContractors : mockContractors);
                        } else {
                            setContractors(mockContractors);
                        }
                    }
                } else {
                    // Search contractors by specific type
                    const searchData = await apiService.searchContractors({
                        state: searchState,
                        contractor_type: categoryType,
                        location: location,
                        radius: searchRadius
                    });
                    
                    console.log('Search response (specific):', searchData);
                    console.log('Search params:', { state: searchState, contractor_type: categoryType, location, radius: searchRadius });
                    console.log('Checking conditions:', {
                        success: searchData.success,
                        hasData: !!searchData.data,
                        hasContractors: !!(searchData.data && searchData.data.contractors),
                        contractorsLength: searchData.data?.contractors?.length
                    });
                    
                    if (searchData.success && searchData.data && searchData.data.contractors && Array.isArray(searchData.data.contractors)) {
                        const mappedContractors = searchData.data.contractors.map((c: any, index: number) => ({
                            id: index + 1,
                            name: c.name || `Contractor ${index + 1}`,
                            specialty: c.specialty || c.license_type || categoryType,
                            rating: c.rating || 0,
                            reviews: c.total_reviews || 0,
                            avatar: `https://picsum.photos/seed/${c.contractor_id || index}/40/40`,
                            // PRESERVE REAL DATA from files
                            phone: c.phone || '',
                            email: c.email || '',
                            address: c.address || '',
                            license_number: c.license_number || '',
                            license_status: c.insurance_status || c.license_status || '',
                            contractor_id: c.contractor_id || '',
                            data_source: c.data_source || '',
                            // Additional fields
                            zipcode: c.zipcode || '',
                            city: c.city || '',
                            state: c.state || '',
                            county: c.county || '',
                            issue_date: c.issue_date || '',
                            expiration_date: c.expiration_date || ''
                        }));
                        console.log('Mapped contractors with real data:', mappedContractors);
                        console.log('Sample contractor data:', mappedContractors[0]);
                        setContractors(mappedContractors);
                        setLoading(false);
                    } else {
                        console.log('No contractors in response, using mock data');
                        setLoading(false);
                        // Generate mock contractors for the category
                        const categoryMockContractors = mockContractors.map((c, index) => ({
                            ...c,
                            id: index + 1,
                            specialty: categoryType,
                            name: `${categoryType} ${index + 1}`
                        }));
                        setContractors(categoryMockContractors);
                    }
                }
            } catch (err: any) {
                console.error('Error searching contractors:', err);
                console.error('Error details:', {
                    message: err?.message,
                    response: err?.response?.data,
                    status: err?.response?.status
                });
                
                // Only show error if it's not a network issue or if we have no contractors
                if (contractors.length === 0) {
                    setError(err?.response?.data?.detail || err?.message || 'Failed to search contractors. Please try again.');
                } else {
                    // If we have some contractors, just log the error but don't show it
                    console.warn('Error occurred but contractors were already loaded');
                    setError(null);
                }
                
                // Fall back to mock data only if we have no contractors
                if (contractors.length === 0) {
                    setContractors(mockContractors);
                }
            } finally {
                setLoading(false);
            }
        } else {
            setError('Please enter a city or zip code to search');
        }
    };

    const handleClearLocationSearch = () => {
        setSearchState('New Jersey');
        setSearchCity('');
        setSearchZip('');
        setSearchRadius(50);
        setSearchContractorType('all');
        setUseLocationSearch(false);
        setSearchPerformed(false);
    };

    return (
        <div className="p-8">
            <header className="flex justify-between items-center mb-6">
                <h1 className="text-3xl font-bold text-white">Local Contractors - Grand Lake Residence</h1>
            </header>

            {/* Location Search Form */}
            <Card className="p-4 mb-6">
                <h2 className="text-lg font-semibold text-white mb-4">Search Contractors</h2>
                <div className="grid grid-cols-1 md:grid-cols-6 gap-4">
                    <div>
                        <label htmlFor="searchContractorType" className="block text-sm font-medium text-gray-400 mb-1">
                            Contractor Type
                        </label>
                        <select
                            id="searchContractorType"
                            value={searchContractorType}
                            onChange={(e) => setSearchContractorType(e.target.value)}
                            className="w-full bg-gray-800 border border-gray-600 rounded-md px-3 py-2 text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
                        >
                            {contractorCategories.map((category) => (
                                <option key={category.id} value={category.id}>
                                    {category.name}
                                </option>
                            ))}
                        </select>
                    </div>
                    <div>
                        <label htmlFor="searchCity" className="block text-sm font-medium text-gray-400 mb-1">
                            City
                        </label>
                        <input
                            type="text"
                            id="searchCity"
                            value={searchCity}
                            onChange={(e) => setSearchCity(e.target.value)}
                            placeholder="e.g., Newark"
                            className="w-full bg-gray-800 border border-gray-600 rounded-md px-3 py-2 text-white placeholder-gray-500 focus:outline-none focus:ring-2 focus:ring-blue-500"
                        />
                    </div>
                    <div>
                        <label htmlFor="searchState" className="block text-sm font-medium text-gray-400 mb-1">
                            State
                        </label>
                        <select
                            id="searchState"
                            value={searchState}
                            onChange={(e) => setSearchState(e.target.value)}
                            className="w-full bg-gray-800 border border-gray-600 rounded-md px-3 py-2 text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
                        >
                            {usStates.map((state) => (
                                <option key={state} value={state}>
                                    {state}
                                </option>
                            ))}
                        </select>
                    </div>
                    <div>
                        <label htmlFor="searchZip" className="block text-sm font-medium text-gray-400 mb-1">
                            Zip Code
                        </label>
                        <input
                            type="text"
                            id="searchZip"
                            value={searchZip}
                            onChange={(e) => setSearchZip(e.target.value.replace(/\D/g, '').slice(0, 5))}
                            placeholder="e.g., 07102"
                            className="w-full bg-gray-800 border border-gray-600 rounded-md px-3 py-2 text-white placeholder-gray-500 focus:outline-none focus:ring-2 focus:ring-blue-500"
                        />
                    </div>
                    <div>
                        <label htmlFor="searchRadius" className="block text-sm font-medium text-gray-400 mb-1">
                            Radius (miles)
                        </label>
                        <input
                            type="number"
                            id="searchRadius"
                            value={searchRadius}
                            onChange={(e) => setSearchRadius(Math.max(1, Math.min(100, parseInt(e.target.value) || 50)))}
                            min="1"
                            max="100"
                            className="w-full bg-gray-800 border border-gray-600 rounded-md px-3 py-2 text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
                        />
                    </div>
                    <div className="flex items-end gap-2">
                        <button
                            onClick={handleLocationSearch}
                            disabled={!searchCity && !searchZip}
                            className="flex-1 bg-blue-600 hover:bg-blue-700 disabled:bg-gray-700 disabled:cursor-not-allowed text-white font-bold py-2 px-4 rounded transition-colors"
                        >
                            Search
                        </button>
                        {useLocationSearch && (
                            <button
                                onClick={handleClearLocationSearch}
                                className="bg-gray-700 hover:bg-gray-600 text-white font-bold py-2 px-4 rounded transition-colors"
                                title="Clear search"
                            >
                                ✕
                            </button>
                        )}
                    </div>
                </div>
                {useLocationSearch && (searchCity || searchZip) && (
                    <div className="mt-3 text-sm text-blue-400">
                        🔍 Searching for {contractorCategories.find(c => c.id === searchContractorType)?.name || 'All Contractors'} within {searchRadius} miles of {searchCity || ''} {searchZip ? `, ${searchZip}` : ''} in {searchState}
                    </div>
                )}
            </Card>

            {/* Category Tabs */}
            <div className="mb-6 border-b border-gray-700">
                <div className="flex space-x-1 overflow-x-auto">
                    {contractorCategories.map((category) => (
                        <button
                            key={category.id}
                            onClick={() => setActiveCategory(category.id)}
                            className={`px-4 py-2 text-sm font-medium rounded-t-lg transition-colors whitespace-nowrap ${
                                activeCategory === category.id
                                    ? 'bg-blue-600 text-white border-b-2 border-blue-400'
                                    : 'text-gray-400 hover:text-white hover:bg-gray-800'
                            }`}
                        >
                            {category.name}
                        </button>
                    ))}
                </div>
            </div>

            <div className="grid grid-cols-12 gap-6">
                <div className="col-span-12 lg:col-span-3">
                    <Card className="p-4" style={{ position: 'relative', zIndex: 1 }}>
                        <h2 className="text-lg font-semibold text-white mb-4 px-2">
                            {activeCategory === 'all' ? 'Recommended Contractors' : contractorCategories.find(c => c.id === activeCategory)?.name}
                        </h2>
                        {error && (
                            <div className="mb-4 p-3 bg-red-900/20 border border-red-700 rounded-lg">
                                <p className="text-red-400 text-sm">{error}</p>
                            </div>
                        )}
                        {/* Debug info */}
                        <div className="mb-2 p-2 bg-red-500/20 border border-red-500 text-red-300 text-xs">
                            DEBUG: contractors.length = {contractors.length}, loading = {loading ? 'true' : 'false'}
                        </div>
                        {/* Test visible element */}
                        <div className="mb-2 p-2 bg-blue-500 text-white">
                            TEST: If you see this, the Card is rendering. Contractors count: {contractors.length}
                        </div>
                        {contractors.length === 0 ? (
                            <div className="p-6 text-center">
                                <p className="text-gray-400 mb-2">No contractors found</p>
                                <p className="text-gray-500 text-sm">Try adjusting your search criteria</p>
                            </div>
                        ) : (
                            <>
                                <div className="mb-2 text-xs text-gray-500">
                                    Showing {contractors.length} contractor{contractors.length !== 1 ? 's' : ''}
                                </div>
                                <ul className="space-y-2 max-h-[70vh] overflow-y-auto" style={{ minHeight: '100px', listStyle: 'none', padding: 0, margin: 0 }}>
                                    {contractors.map((contractor) => {
                                        console.log('Rendering contractor:', contractor.name, contractor);
                                        return (
                                            <li 
                                                key={contractor.id} 
                                                className="p-3 hover:bg-gray-800 rounded-lg cursor-pointer transition-colors bg-gray-900/50 mb-2"
                                                onClick={() => handleViewContractor(contractor)}
                                                style={{ 
                                                    display: 'block', 
                                                    visibility: 'visible',
                                                    opacity: 1,
                                                    minHeight: '80px',
                                                    border: '1px solid rgba(75, 85, 99, 0.3)'
                                                }}
                                            >
                                                <div className="flex items-center">
                                                    <img src={contractor.avatar} alt={contractor.name} className="w-10 h-10 rounded-full mr-3" />
                                                    <div className="flex-1">
                                                        <p className="font-semibold text-white">{contractor.name}</p>
                                                        <p className="text-xs text-gray-400">{contractor.specialty}</p>
                                                    </div>
                                                </div>
                                                <div className="flex items-center mt-2 text-xs">
                                                    <span className="text-yellow-400">{'★'.repeat(Math.round(contractor.rating))}</span>
                                                    <span className="text-gray-500">{'★'.repeat(5 - Math.round(contractor.rating))}</span>
                                                    <span className="ml-2 text-gray-400">{contractor.rating.toFixed(1)} ({contractor.reviews} reviews)</span>
                                                </div>
                                                <p className="mt-2 text-xs text-blue-400">Click to view details →</p>
                                            </li>
                                        );
                                    })}
                                </ul>
                            </>
                        )}
                    </Card>
                </div>

                <div className="col-span-12 lg:col-span-9 space-y-6">
                    <Card className="p-6">
                        <div className="flex justify-between items-center mb-4">
                            <h2 className="text-xl font-semibold text-white">
                                Bid Comparison - {activeCategory === 'all' ? 'All Types' : contractorCategories.find(c => c.id === activeCategory)?.name}
                            </h2>
                            <span className="text-sm text-gray-400">
                                {contractors.length} {contractors.length === 1 ? 'contractor' : 'contractors'} found
                            </span>
                        </div>
                        <div className="overflow-x-auto">
                            <table className="w-full text-left">
                                <thead className="border-b border-gray-700">
                                    <tr>
                                        <th className="p-3 text-sm font-semibold text-gray-400">Contractor</th>
                                        <th className="p-3 text-sm font-semibold text-gray-400">Bid Amount</th>
                                        <th className="p-3 text-sm font-semibold text-gray-400">Estimated Duration</th>
                                        <th className="p-3 text-sm font-semibold text-gray-400">Status</th>
                                        <th className="p-3 text-sm font-semibold text-gray-400">Action</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    {bids.map((bid, index) => {
                                        const contractor = mockContractors.find(c => c.id === bid.contractorId);
                                        return (
                                        <tr key={index} className={`border-b border-gray-800 ${bid.status === 'Accepted' || bid.status === 'Assigned' ? 'bg-green-900/20' : 'hover:bg-gray-800/50'}`}>
                                            <td className="p-3 font-medium text-white flex items-center">
                                                <img src={contractor?.avatar} alt={bid.contractorName} className="w-8 h-8 rounded-full mr-3" />
                                                {bid.contractorName}
                                            </td>
                                            <td className="p-3 text-gray-300 font-mono">${bid.amount.toLocaleString()}</td>
                                            <td className="p-3 text-gray-300">{bid.duration}</td>
                                            <td className="p-3"><StatusBadge status={bid.status} /></td>
                                            <td className="p-3">
                                                {bid.status === 'Pending Review' && (
                                                     <button onClick={() => handleSelectBid(bid.contractorId)} className="bg-blue-600 hover:bg-blue-700 text-white text-sm font-bold py-1 px-3 rounded transition-colors">
                                                        Select
                                                    </button>
                                                )}
                                            </td>
                                        </tr>
                                    )})}
                                </tbody>
                            </table>
                        </div>
                    </Card>

                    <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                        <Card className="p-6">
                            <h2 className="text-xl font-semibold text-white mb-4">New Bid Request</h2>
                            <form className="space-y-4">
                                <div>
                                    <label htmlFor="trade" className="text-sm font-medium text-gray-400 block mb-1">Select Trade/Service</label>
                                    <select id="trade" className="w-full bg-gray-800 border border-gray-600 rounded-md px-3 py-2 text-white focus:outline-none focus:ring-2 focus:ring-blue-500">
                                        <option>Plumbing</option>
                                        <option>Electrical</option>
                                        <option>HVAC</option>
                                    </select>
                                </div>
                                <button type="button" className="w-full bg-indigo-600 hover:bg-indigo-700 text-white font-bold py-2 px-4 rounded transition-colors">Send Request</button>
                            </form>
                        </Card>
                         <Card className="p-6">
                            <h2 className="text-xl font-semibold text-white mb-4">Activity Feed</h2>
                            <ul className="space-y-3 text-sm max-h-32 overflow-y-auto">
                                <li className="text-gray-400"><span className="font-semibold text-green-400">Bid accepted</span> from Prime Builders <span className="text-gray-500 float-right">2m ago</span></li>
                                <li className="text-gray-400"><span className="font-semibold text-blue-400">New bid received</span> from ConstructCo <span className="text-gray-500 float-right">1h ago</span></li>
                                <li className="text-gray-400"><span className="font-semibold text-indigo-400">Bid request sent</span> for Plumbing <span className="text-gray-500 float-right">3h ago</span></li>
                            </ul>
                        </Card>
                    </div>
                </div>
            </div>

            {/* Contractor Detail Modal */}
            {selectedContractor && (
                <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 overflow-y-auto">
                    <div className="bg-[#161B22] border border-gray-700 rounded-lg p-6 w-full max-w-5xl max-h-[90vh] overflow-y-auto m-4">
                        <div className="flex justify-between items-start mb-6">
                            <div className="flex items-center">
                                <img src={selectedContractor.avatar} alt={selectedContractor.name} className="w-16 h-16 rounded-full mr-4" />
                                <div>
                                    <h2 className="text-3xl font-bold text-white mb-1">{selectedContractor.name}</h2>
                                    <p className="text-gray-400">{selectedContractor.specialty}</p>
                                </div>
                            </div>
                            <button
                                onClick={() => {
                                    setSelectedContractor(null);
                                    setContractorDetails(null);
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
                        ) : contractorDetails && (
                            <div className="space-y-6">
                                {/* Contact Information */}
                                <Card>
                                    <h3 className="text-xl font-semibold text-white mb-4">Contact Information</h3>
                                    <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                                        <div>
                                            <p className="text-sm text-gray-400">Address</p>
                                            <p className="text-white">{contractorDetails.address || 'Address not available'}</p>
                                        </div>
                                        <div>
                                            <p className="text-sm text-gray-400">Phone</p>
                                            <p className="text-white">{contractorDetails.phone || 'Phone not available'}</p>
                                        </div>
                                        <div>
                                            <p className="text-sm text-gray-400">Email</p>
                                            <p className="text-white">{contractorDetails.email || 'Email not available'}</p>
                                        </div>
                                        {contractorDetails.license_number && (
                                            <div>
                                                <p className="text-sm text-gray-400">License Number</p>
                                                <p className="text-white">{contractorDetails.license_number}</p>
                                            </div>
                                        )}
                                        {contractorDetails.license_status && (
                                            <div>
                                                <p className="text-sm text-gray-400">License Status</p>
                                                <p className="text-white">{contractorDetails.license_status}</p>
                                            </div>
                                        )}
                                        <div>
                                            <p className="text-sm text-gray-400">Rating</p>
                                            <div className="flex items-center">
                                                <span className="text-yellow-400 text-lg">{'★'.repeat(Math.round(selectedContractor.rating))}</span>
                                                <span className="text-gray-500 text-lg">{'★'.repeat(5 - Math.round(selectedContractor.rating))}</span>
                                                <span className="ml-2 text-white">{selectedContractor.rating.toFixed(1)} ({selectedContractor.reviews} reviews)</span>
                                            </div>
                                        </div>
                                    </div>
                                </Card>

                                {/* License Information - Use REAL data from files first */}
                                {(contractorDetails.license_number || contractorDetails.license) && (
                                    <Card>
                                        <h3 className="text-xl font-semibold text-white mb-4">License Information</h3>
                                        <div className="grid grid-cols-2 md:grid-cols-3 gap-4">
                                            {/* REAL DATA from contractor files - PRIORITY */}
                                            {contractorDetails.license_number && (
                                                <div>
                                                    <p className="text-sm text-gray-400">License Number</p>
                                                    <p className="text-white font-mono">{contractorDetails.license_number}</p>
                                                </div>
                                            )}
                                            {contractorDetails.license_status && (
                                                <div>
                                                    <p className="text-sm text-gray-400">Status</p>
                                                    <span className={`px-2 py-1 text-xs rounded-full ${
                                                        contractorDetails.license_status === 'Active' 
                                                            ? 'bg-green-800 text-green-300' 
                                                            : contractorDetails.license_status === 'Expired'
                                                            ? 'bg-red-800 text-red-300'
                                                            : 'bg-yellow-800 text-yellow-300'
                                                    }`}>
                                                        {contractorDetails.license_status}
                                                    </span>
                                                </div>
                                            )}
                                            {contractorDetails.expiration_date && (
                                                <div>
                                                    <p className="text-sm text-gray-400">Expiration Date</p>
                                                    <p className="text-white">{contractorDetails.expiration_date}</p>
                                                </div>
                                            )}
                                            {contractorDetails.issue_date && (
                                                <div>
                                                    <p className="text-sm text-gray-400">Issue Date</p>
                                                    <p className="text-white">{contractorDetails.issue_date}</p>
                                                </div>
                                            )}
                                            {contractorDetails.specialty && (
                                                <div>
                                                    <p className="text-sm text-gray-400">License Type</p>
                                                    <p className="text-white">{contractorDetails.specialty}</p>
                                                </div>
                                            )}
                                            {contractorDetails.county && (
                                                <div>
                                                    <p className="text-sm text-gray-400">County</p>
                                                    <p className="text-white">{contractorDetails.county}</p>
                                                </div>
                                            )}
                                            {/* API-supplemented data (only if verified and different from file data) */}
                                            {contractorDetails.license && contractorDetails.license.verified && (
                                                <>
                                                    {contractorDetails.license.insurance_status && contractorDetails.license.insurance_status !== 'Unknown' && (
                                                        <div>
                                                            <p className="text-sm text-gray-400">Insurance</p>
                                                            <span className={`px-2 py-1 text-xs rounded-full ${
                                                                contractorDetails.license.insurance_status === 'Current' 
                                                                    ? 'bg-green-800 text-green-300' 
                                                                    : 'bg-yellow-800 text-yellow-300'
                                                            }`}>
                                                                {contractorDetails.license.insurance_status}
                                                            </span>
                                                        </div>
                                                    )}
                                                    {contractorDetails.license.bond_status && contractorDetails.license.bond_status !== 'Unknown' && (
                                                        <div>
                                                            <p className="text-sm text-gray-400">Bond Status</p>
                                                            <span className={`px-2 py-1 text-xs rounded-full ${
                                                                contractorDetails.license.bond_status === 'Active' 
                                                                    ? 'bg-green-800 text-green-300' 
                                                                    : 'bg-red-800 text-red-300'
                                                            }`}>
                                                                {contractorDetails.license.bond_status}
                                                            </span>
                                                        </div>
                                                    )}
                                                    {contractorDetails.license.violations !== undefined && (
                                                        <div>
                                                            <p className="text-sm text-gray-400">Violations</p>
                                                            <p className="text-white">{contractorDetails.license.violations || 0}</p>
                                                        </div>
                                                    )}
                                                </>
                                            )}
                                            {/* Fallback: Show API data only if no file data available */}
                                            {!contractorDetails.license_number && contractorDetails.license && (
                                                <>
                                                    <div>
                                                        <p className="text-sm text-gray-400">License Number</p>
                                                        <p className="text-white font-mono">{contractorDetails.license.license_number || 'Not available'}</p>
                                                    </div>
                                                    <div>
                                                        <p className="text-sm text-gray-400">Status</p>
                                                        <span className={`px-2 py-1 text-xs rounded-full ${
                                                            contractorDetails.license.license_status === 'Active' 
                                                                ? 'bg-green-800 text-green-300' 
                                                                : 'bg-red-800 text-red-300'
                                                        }`}>
                                                            {contractorDetails.license.license_status || 'Unknown'}
                                                        </span>
                                                    </div>
                                                    {contractorDetails.license.expiration_date && (
                                                        <div>
                                                            <p className="text-sm text-gray-400">Expiration</p>
                                                            <p className="text-white">{contractorDetails.license.expiration_date}</p>
                                                        </div>
                                                    )}
                                                </>
                                            )}
                                        </div>
                                    </Card>
                                )}

                                {/* AI Analysis */}
                                {contractorDetails.analysis && (
                                    <Card>
                                        <h3 className="text-xl font-semibold text-white mb-4">AI Analysis</h3>
                                        <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-4">
                                            <div className="text-center p-3 bg-gray-800 rounded-lg">
                                                <p className="text-2xl font-bold text-blue-400">{contractorDetails.analysis.ai_score}</p>
                                                <p className="text-xs text-gray-400">AI Score</p>
                                            </div>
                                            <div className="text-center p-3 bg-gray-800 rounded-lg">
                                                <p className="text-2xl font-bold text-green-400">{contractorDetails.analysis.quality_score}</p>
                                                <p className="text-xs text-gray-400">Quality</p>
                                            </div>
                                            <div className="text-center p-3 bg-gray-800 rounded-lg">
                                                <p className="text-2xl font-bold text-yellow-400">{contractorDetails.analysis.reliability_score}</p>
                                                <p className="text-xs text-gray-400">Reliability</p>
                                            </div>
                                            <div className="text-center p-3 bg-gray-800 rounded-lg">
                                                <p className="text-2xl font-bold text-purple-400">{contractorDetails.analysis.value_score}</p>
                                                <p className="text-xs text-gray-400">Value</p>
                                            </div>
                                        </div>
                                        <div className="mt-4">
                                            <p className="text-sm text-gray-400 mb-2">Risk Level</p>
                                            <span className={`px-3 py-1 rounded-full text-sm font-semibold ${
                                                contractorDetails.analysis.risk_level === 'Low' 
                                                    ? 'bg-green-800 text-green-300' 
                                                    : contractorDetails.analysis.risk_level === 'Medium'
                                                    ? 'bg-yellow-800 text-yellow-300'
                                                    : 'bg-red-800 text-red-300'
                                            }`}>
                                                {contractorDetails.analysis.risk_level} Risk
                                            </span>
                                        </div>
                                        <div className="mt-4">
                                            <p className="text-sm text-gray-400 mb-2">Analysis Summary</p>
                                            <p className="text-white">{contractorDetails.analysis.analysis_summary}</p>
                                        </div>
                                        <div className="mt-4 grid grid-cols-1 md:grid-cols-2 gap-4">
                                            <div>
                                                <p className="text-sm text-gray-400 mb-2">Strengths</p>
                                                <ul className="space-y-1">
                                                    {contractorDetails.analysis.strengths?.map((strength: string, index: number) => (
                                                        <li key={index} className="text-white text-sm flex items-start">
                                                            <span className="text-green-400 mr-2">✓</span>
                                                            {strength}
                                                        </li>
                                                    ))}
                                                </ul>
                                            </div>
                                            <div>
                                                <p className="text-sm text-gray-400 mb-2">Areas for Improvement</p>
                                                <ul className="space-y-1">
                                                    {contractorDetails.analysis.areas_for_improvement?.map((area: string, index: number) => (
                                                        <li key={index} className="text-white text-sm flex items-start">
                                                            <span className="text-yellow-400 mr-2">→</span>
                                                            {area}
                                                        </li>
                                                    ))}
                                                </ul>
                                            </div>
                                        </div>
                                        <div className="mt-4 p-3 bg-blue-900/20 border border-blue-700 rounded-lg">
                                            <p className="text-sm text-blue-300 font-semibold">{contractorDetails.analysis.recommendation}</p>
                                        </div>
                                    </Card>
                                )}

                                {/* Review Analysis */}
                                {contractorDetails.reviews && (
                                    <Card>
                                        <h3 className="text-xl font-semibold text-white mb-4">Review Analysis</h3>
                                        <div className="mb-4">
                                            <p className="text-sm text-gray-400 mb-2">Total Reviews Analyzed</p>
                                            <p className="text-2xl font-bold text-white">{contractorDetails.reviews.total_reviews_analyzed}</p>
                                        </div>
                                        {contractorDetails.reviews.sentiment_analysis && (
                                            <div className="grid grid-cols-3 gap-4 mb-4">
                                                <div className="text-center p-3 bg-green-900/20 rounded-lg">
                                                    <p className="text-2xl font-bold text-green-400">{contractorDetails.reviews.sentiment_analysis.positive}%</p>
                                                    <p className="text-xs text-gray-400">Positive</p>
                                                </div>
                                                <div className="text-center p-3 bg-gray-800 rounded-lg">
                                                    <p className="text-2xl font-bold text-gray-400">{contractorDetails.reviews.sentiment_analysis.neutral}%</p>
                                                    <p className="text-xs text-gray-400">Neutral</p>
                                                </div>
                                                <div className="text-center p-3 bg-red-900/20 rounded-lg">
                                                    <p className="text-2xl font-bold text-red-400">{contractorDetails.reviews.sentiment_analysis.negative}%</p>
                                                    <p className="text-xs text-gray-400">Negative</p>
                                                </div>
                                            </div>
                                        )}
                                        {contractorDetails.reviews.key_themes && (
                                            <div className="mb-4">
                                                <p className="text-sm text-gray-400 mb-2">Key Themes</p>
                                                <div className="space-y-2">
                                                    {Object.entries(contractorDetails.reviews.key_themes).map(([theme, data]: [string, any]) => (
                                                        <div key={theme} className="flex justify-between items-center p-2 bg-gray-800 rounded">
                                                            <span className="text-white capitalize">{theme}</span>
                                                            <div className="flex items-center space-x-2">
                                                                <span className="text-gray-400 text-sm">{data.mentions} mentions</span>
                                                                <span className={`px-2 py-1 text-xs rounded ${
                                                                    data.sentiment === 'positive' ? 'bg-green-800 text-green-300' :
                                                                    data.sentiment === 'negative' ? 'bg-red-800 text-red-300' :
                                                                    'bg-gray-700 text-gray-300'
                                                                }`}>
                                                                    {data.sentiment}
                                                                </span>
                                                            </div>
                                                        </div>
                                                    ))}
                                                </div>
                                            </div>
                                        )}
                                        {contractorDetails.reviews.ai_insights && (
                                            <div>
                                                <p className="text-sm text-gray-400 mb-2">AI Insights</p>
                                                <ul className="space-y-2">
                                                    {contractorDetails.reviews.ai_insights.map((insight: string, index: number) => (
                                                        <li key={index} className="text-white text-sm flex items-start">
                                                            <span className="text-blue-400 mr-2">💡</span>
                                                            {insight}
                                                        </li>
                                                    ))}
                                                </ul>
                                            </div>
                                        )}
                                    </Card>
                                )}

                                {/* Individual Reviews */}
                                {contractorDetails.individualReviews && contractorDetails.individualReviews.reviews && (
                                    <Card>
                                        <h3 className="text-xl font-semibold text-white mb-4">
                                            Customer Reviews 
                                            <span className="text-sm text-gray-400 ml-2">
                                                ({contractorDetails.individualReviews.total_reviews || contractorDetails.individualReviews.reviews.length} total)
                                            </span>
                                        </h3>
                                        <div className="space-y-4">
                                            {contractorDetails.individualReviews.reviews.map((review: any, index: number) => (
                                                <div key={review.review_id || index} className="p-4 bg-gray-800 rounded-lg border border-gray-700">
                                                    <div className="flex justify-between items-start mb-3">
                                                        <div className="flex items-center">
                                                            <div className="w-10 h-10 rounded-full bg-blue-600 flex items-center justify-center text-white font-semibold mr-3">
                                                                {review.reviewer_name.charAt(0).toUpperCase()}
                                                            </div>
                                                            <div>
                                                                <p className="text-white font-semibold">{review.reviewer_name}</p>
                                                                <div className="flex items-center space-x-2 mt-1">
                                                                    <div className="flex items-center">
                                                                        <span className="text-yellow-400 text-sm">{'★'.repeat(review.rating)}</span>
                                                                        <span className="text-gray-500 text-sm">{'★'.repeat(5 - review.rating)}</span>
                                                                    </div>
                                                                    {review.verified && (
                                                                        <span className="px-2 py-0.5 bg-green-800 text-green-300 text-xs rounded-full">
                                                                            Verified
                                                                        </span>
                                                                    )}
                                                                </div>
                                                            </div>
                                                        </div>
                                                        <div className="text-right">
                                                            <p className="text-xs text-gray-400">{review.date}</p>
                                                            <p className="text-xs text-gray-500 mt-1">{review.source}</p>
                                                        </div>
                                                    </div>
                                                    <p className="text-white text-sm leading-relaxed mb-3">{review.review_text}</p>
                                                    {review.helpful_count !== undefined && (
                                                        <div className="flex items-center text-xs text-gray-400">
                                                            <span className="mr-2">👍 {review.helpful_count} helpful</span>
                                                        </div>
                                                    )}
                                                </div>
                                            ))}
                                        </div>
                                    </Card>
                                )}

                                {/* Past Projects */}
                                {contractorDetails.past_projects && (
                                    <Card>
                                        <h3 className="text-xl font-semibold text-white mb-4">Past Projects</h3>
                                        <div className="space-y-3">
                                            {contractorDetails.past_projects.map((project: any, index: number) => (
                                                <div key={index} className="p-4 bg-gray-800 rounded-lg">
                                                    <div className="flex justify-between items-start mb-2">
                                                        <div>
                                                            <p className="text-white font-semibold">{project.name}</p>
                                                            <p className="text-sm text-gray-400">{project.year}</p>
                                                        </div>
                                                        <span className={`px-2 py-1 text-xs rounded-full ${
                                                            project.status === 'Completed' 
                                                                ? 'bg-green-800 text-green-300' 
                                                                : 'bg-blue-800 text-blue-300'
                                                        }`}>
                                                            {project.status}
                                                        </span>
                                                    </div>
                                                    <p className="text-sm text-gray-400">Value: <span className="text-white">${project.value.toLocaleString()}</span></p>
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

export default Contractors;
