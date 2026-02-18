import React from 'react';
import { Routes, Route } from 'react-router-dom';
import { useAuth } from 'react-oidc-context';
import Navbar from './components/Navbar';
import Home from './pages/Home';
import DataList from './pages/DataList';
import DataDetail from './pages/DataDetail';

function App() {
  const auth = useAuth();

  if (auth.isLoading) {
    return <div className="loading">Loading...</div>;
  }

  return (
    <div className="app">
      <div className="container">
        <Navbar />
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/callback" element={<div className="loading">Processing login...</div>} />
          <Route path="/data" element={<DataList />} />
          <Route path="/data/:id" element={<DataDetail />} />
        </Routes>
      </div>
    </div>
  );
}

export default App;
