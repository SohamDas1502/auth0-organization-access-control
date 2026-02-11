import React, { useState, useEffect } from 'react';
import { useAuth0 } from '@auth0/auth0-react';
import { useParams, Link } from 'react-router-dom';
import axios from 'axios';

const DataDetail = () => {
  const { id } = useParams();
  const { getAccessTokenSilently } = useAuth0();
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchDataDetail = async () => {
      try {
        const token = await getAccessTokenSilently();
        const response = await axios.get(
          `${process.env.REACT_APP_API_URL}/api/data/${id}`,
          {
            headers: {
              Authorization: `Bearer ${token}`,
            },
          }
        );
        setData(response.data);
        setLoading(false);
      } catch (err) {
        console.error('Error fetching data detail:', err);
        
        // Check if it's a 403 error (unauthorized access)
        if (err.response && err.response.status === 403) {
          setError('UNAUTHORIZED: The contents of this title is not part of your organization');
          alert('Unauthorized access. The contents of this title is not part of your organization');
        } else {
          setError('Failed to load data details');
        }
        setLoading(false);
      }
    };

    fetchDataDetail();
  }, [id, getAccessTokenSilently]);

  if (loading) {
    return <div className="loading">Loading...</div>;
  }

  if (error) {
    return (
      <div className="data-detail">
        <div className="error">{error}</div>
        <Link to="/data" className="back-btn">
          ← Back to Data List
        </Link>
      </div>
    );
  }

  if (!data) {
    return (
      <div className="data-detail">
        <div className="error">Data not found or you don't have access</div>
        <Link to="/data" className="back-btn">
          ← Back to Data List
        </Link>
      </div>
    );
  }

  return (
    <div className="data-detail">
      <div style={{ 
        background: '#22c55e', 
        color: 'white', 
        padding: '10px 20px', 
        marginBottom: '20px',
        fontWeight: 'bold',
        border: '2px solid #16a34a'
      }}>
        ✓ AUTHORIZED - Access Granted
      </div>
      <h2>{data.title}</h2>
      <p style={{ color: '#999', marginBottom: '20px' }}>
        Organization ID: {data.organization_id}
      </p>
      <div className="content">
        <p>{data.content}</p>
      </div>
      <Link to="/data" className="back-btn">
        ← Back to Data List
      </Link>
    </div>
  );
};

export default DataDetail;
