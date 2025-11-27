import React from 'react';
import { logout } from '../api';

function Logout({ setIsAuthenticated }) {
  const handleLogout = () => {
    logout();
    setIsAuthenticated(false);
  };

  return <button onClick={handleLogout}>Logout</button>;
}

export default Logout;
