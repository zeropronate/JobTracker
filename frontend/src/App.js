import React, { useState } from 'react';
import Signup from './components1/Signup';
import Login from './components1/Login';
import JobList from './components1/JobList';
import JobForm from './components1/JobForm';
import RefreshToken from './components1/RefreshToken';
import Logout from './components1/Logout';

function App() {
  const [isAuthenticated, setIsAuthenticated] = useState(!!localStorage.getItem('access_token'));

  return (
    <div style={{ maxWidth: 600, margin: 'auto', padding: 20 }}>
      <h1>Job Tracker Frontend</h1>
      {!isAuthenticated ? (
        <>
          <Signup setIsAuthenticated={setIsAuthenticated} />
          <Login setIsAuthenticated={setIsAuthenticated} />
        </>
      ) : (
        <>
          <Logout setIsAuthenticated={setIsAuthenticated} />
          <RefreshToken setIsAuthenticated={setIsAuthenticated} />
          <JobForm />
          <JobList />
        </>
      )}
    </div>
  );
}

export default App;
