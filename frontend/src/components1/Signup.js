import React, { useState } from 'react';
import { signup, setTokens } from '../api';

function Signup({ setIsAuthenticated }) {
  const [form, setForm] = useState({ username: '', email: '', password: '' });
  const [message, setMessage] = useState('');

  const handleChange = e => setForm({ ...form, [e.target.name]: e.target.value });

  const handleSubmit = async e => {
    e.preventDefault();
    const res = await signup(form);
    if (res.id) {
      setMessage('Signup successful! Please login.');
    } else {
      setMessage(res.detail || 'Signup failed');
    }
  };

  return (
    <form onSubmit={handleSubmit} style={{ marginBottom: 20 }}>
      <h2>Sign Up</h2>
      <input name="username" placeholder="Username" value={form.username} onChange={handleChange} required />
      <input name="email" placeholder="Email" value={form.email} onChange={handleChange} required />
      <input name="password" type="password" placeholder="Password" value={form.password} onChange={handleChange} required />
      <button type="submit">Sign Up</button>
      <div>{message}</div>
    </form>
  );
}

export default Signup;

