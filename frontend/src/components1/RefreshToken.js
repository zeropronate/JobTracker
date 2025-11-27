import React from 'react';
import { refreshToken, setTokens } from '../api';

function RefreshToken({ setIsAuthenticated }) {
  const handleRefresh = async () => {
    const res = await refreshToken();
    if (res.access_token) {
      setTokens(res.access_token, localStorage.getItem('refresh_token'));
      alert('Access token refreshed!');
    } else {
      alert('Refresh failed. Please login again.');
      setIsAuthenticated(false);
    }
  };

  return <button onClick={handleRefresh}>Refresh Access Token</button>;
}

export default RefreshToken;
