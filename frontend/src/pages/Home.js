import React, { useEffect } from 'react';
import { useAuth0 } from '@auth0/auth0-react';
import { useNavigate } from 'react-router-dom';

const Home = () => {
  const { isAuthenticated, loginWithRedirect } = useAuth0();
  const navigate = useNavigate();

  useEffect(() => {
    if (isAuthenticated) {
      navigate('/data');
    }
  }, [isAuthenticated, navigate]);

  return (
    <div className="welcome">
      <h2>Welcome to Organization-Based Access Control</h2>
      <p>Login to view and access data based on your organization membership</p>
      {!isAuthenticated && (
        <button className="btn btn-primary" onClick={() => loginWithRedirect()}>
          Login with Auth0
        </button>
      )}
    </div>
  );
};

export default Home;
