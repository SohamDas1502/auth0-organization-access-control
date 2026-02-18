import React, { useEffect } from 'react';
import { useAuth } from 'react-oidc-context';
import { useNavigate } from 'react-router-dom';

const Home = () => {
  const auth = useAuth();
  const navigate = useNavigate();

  useEffect(() => {
    if (auth.isAuthenticated) {
      navigate('/data');
    }
  }, [auth.isAuthenticated, navigate]);

  return (
    <div className="welcome">
      <h2>Welcome to Organization-Based Access Control</h2>
      <p>Login to view and access data based on your organization membership</p>
      {!auth.isAuthenticated && (
        <button className="btn btn-primary" onClick={() => auth.signinRedirect()}>
          Login with Auth0
        </button>
      )}
    </div>
  );
};

export default Home;
