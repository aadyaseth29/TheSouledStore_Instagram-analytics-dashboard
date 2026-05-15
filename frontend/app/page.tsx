'use client';
import { useState, useEffect } from 'react';
import instagramData from '../../backend/insights.json'

export default function AnalyticsDashboard() {
  const [activeSort, setActiveSort] = useState('likes');
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    const timer = setTimeout(() => {
      setIsLoading(false);
    }, 500); 
    return () => clearTimeout(timer);
  }, []);

  // 1. Get the list
  let dataToShow: any[] = [];
  if (activeSort === 'views') {
    dataToShow = instagramData['top_viewed_posts'] || []; 
  } else if (activeSort === 'likes') {
    dataToShow = instagramData['top_liked_posts'] || [];
  } else if (activeSort === 'comments') {
    dataToShow = instagramData['top_commented_posts'] || [];
  }

  // 2. FORCE SORT IT: This guarantees the highest number is always at the very top!
  const guaranteedSortedData = [...dataToShow].sort((a, b) => {
    // We use || 0 just in case a post is missing a number
    if (activeSort === 'likes') return (b.likes || 0) - (a.likes || 0);
    if (activeSort === 'comments') return (b.comments || 0) - (a.comments || 0);
    if (activeSort === 'views') return (b.views || 0) - (a.views || 0);
    return 0;
  });

  return (
    <div className="dashboard-container">
      <header className="dashboard-header">
        <div className="title-wrapper">
          <img 
            src="/logo.jpg"   /* <--- Changed this to .jpg! */
            alt="Souled Store Logo" 
            style={{ height: '40px', width: 'auto', borderRadius: '8px' }} 
          />
          <h1>TheSouledStore Analytics Dashboard</h1>
        </div>
      </header>

      <main className="dashboard-main">
        <div className="sort-controls">
          <button 
            className={`sort-button ${activeSort === 'likes' ? 'active' : ''}`}
            onClick={() => setActiveSort('likes')}
          
          >
            Top Liked
          </button>
          <button 
            className={`sort-button ${activeSort === 'comments' ? 'active' : ''}`}
            onClick={() => setActiveSort('comments')}
          >
            Top Commented
          </button>
          <button 
            className={`sort-button ${activeSort === 'views' ? 'active' : ''}`}
            onClick={() => setActiveSort('views')}
          >
            Top Viewed
          </button>
        </div>

        {isLoading ? (
          <div className="empty-state">
            <div className="spinner"></div>
            <p>Loading analytics data...</p>
          </div>
        ) : guaranteedSortedData.length === 0 ? (
          <div className="empty-state">
            <div className="empty-state-icon">
              <svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
                <rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect>
                <line x1="3" y1="9" x2="21" y2="9"></line>
                <line x1="9" y1="21" x2="9" y2="9"></line>
              </svg>
            </div>
            <h2>No analytics data available</h2>
            <p>Could not find data for this category. Check your JSON file keys.</p>
          </div>
        ) : (
          <div className="table-container">
            <table className="analytics-table">
              <thead>
                <tr>
                  <th>Caption Theme</th>
                  <th>Total Views</th>
                  <th>Total Likes</th>
                  <th>Comments</th>
                </tr>
              </thead>
              <tbody>
                {/* 3. Render the guaranteed sorted data */}
                {guaranteedSortedData.map((item, index) => (
                  <tr key={item.id || index}>
                    <td className="metric-cell">{item.caption_theme || item.caption || item.text || "Unknown Post"}</td>
                    <td className="metric-cell">{item.video_views?.toLocaleString() || 0}</td>
                    <td className="metric-cell">{item.likes?.toLocaleString() || 0}</td>
                    <td className="metric-cell">{item.comments?.toLocaleString() || 0}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </main>
    </div>
  );
}
