import React, { useState, useEffect } from 'react';
import { useAuth } from 'react-oidc-context';
import { useNavigate } from 'react-router-dom';
import axios from 'axios';

const DataList = () => {
  const auth = useAuth();
  const [data, setData] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const navigate = useNavigate();

  useEffect(() => {
    if (!auth.isAuthenticated) {
      auth.signinRedirect();
      return;
    }

    const fetchData = async () => {
      try {
        const token = auth.user?.access_token;
        const response = await axios.get(
          `${process.env.REACT_APP_API_URL}/api/data`,
          {
            headers: {
              Authorization: `Bearer ${token}`,
            },
          }
        );
        setData(response.data);
        setLoading(false);
      } catch (err) {
        console.error('Error fetching data:', err);
        setError('Failed to load data');
        setLoading(false);
      }
    };

    fetchData();
  }, [auth]);

  const handleAccessClick = (id) => {
    navigate(`/data/${id}`);
  };

  if (loading) {
    return <div className="loading">Loading data...</div>;
  }

  return (
    <div className="data-list">
      <h2>All Organization Data</h2>
      {error && <div className="error">{error}</div>}
      <div className="data-items">
        {data.length === 0 ? (
          <p>No data available</p>
        ) : (
          data.map((item) => (
            <div key={item.id} className="data-item">
              <div className="data-item-info">
                <h3>{item.title}</h3>
                <p>Organization ID: {item.organization_id}</p>
              </div>
              <button
                className="btn-access"
                onClick={() => handleAccessClick(item.id)}
              >
                Access
              </button>
            </div>
          ))
        )}
      </div>
    </div>
  );
};

export default DataList;
