import React from 'react';
import { useAuth0 } from '@auth0/auth0-react';

const Navbar = () => {
  const { user, isAuthenticated, loginWithRedirect, logout } = useAuth0();

  return (
    <nav className="navbar">
      <h1>Auth0 Org Access Control</h1>
      <div className="user-info">
        {isAuthenticated ? (
          <>
            <p>Welcome, {user.name}</p>
            <button
              className="btn btn-secondary"
              onClick={() => logout({ returnTo: window.location.origin })}
            >
              Logout
            </button>
          </>
        ) : (
          <button className="btn btn-primary" onClick={() => loginWithRedirect()}>
            Login
          </button>
        )}
      </div>
    </nav>
  );
};

export default Navbar;
