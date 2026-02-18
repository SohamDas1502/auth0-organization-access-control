import React from 'react';
import { useAuth } from 'react-oidc-context';

const Navbar = () => {
  const auth = useAuth();

  return (
    <nav className="navbar">
      <h1>OIDC Organization Access Control</h1>
      <div className="user-info">
        {auth.isAuthenticated ? (
          <>
            <p>Welcome, {auth.user?.profile?.name || auth.user?.profile?.email}</p>
            <button
              className="btn btn-secondary"
              onClick={() => auth.removeUser()}
            >
              Logout
            </button>
          </>
        ) : (
          <button className="btn btn-primary" onClick={() => auth.signinRedirect()}>
            Login with Auth0
          </button>
        )}
      </div>
    </nav>
  );
};

export default Navbar;
