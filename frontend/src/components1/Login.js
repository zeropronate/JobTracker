import React, { useState } from 'react';
import { login, setTokens } from '../api';

function Login({ setIsAuthenticated }) {
  const [form, setForm] = useState({ username: '', password: '' });
  const [message, setMessage] = useState('');

  const handleChange = e => setForm({ ...form, [e.target.name]: e.target.value });

  const handleSubmit = async e => {
    e.preventDefault();
    const res = await login(form);
    if (res.access_token) {
      setTokens(res.access_token, res.refresh_token);
      setIsAuthenticated(true);
      setMessage('Login successful!');
    } else {
      setMessage(res.detail || 'Login failed');
    }
  };

  return (
    <form onSubmit={handleSubmit} style={{ marginBottom: 20 }}>
      <h2>Login</h2>
      <input name="username" placeholder="Username" value={form.username} onChange={handleChange} required />
      <input name="password" type="password" placeholder="Password" value={form.password} onChange={handleChange} required />
      <button type="submit">Login</button>
      <div>{message}</div>
    </form>
  );
}

export default Login;

