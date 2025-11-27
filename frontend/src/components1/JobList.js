import React, { useEffect, useState } from 'react';
import { getJobs, updateJob, deleteJob } from '../api';

function JobList() {
  const [jobs, setJobs] = useState([]);
  const [editId, setEditId] = useState(null);
  const [editForm, setEditForm] = useState({ title: '', company: '', status: 'applied', applied_date: '', notes: '' });
  const [message, setMessage] = useState('');

  const fetchJobs = async () => {
    const res = await getJobs();
    setJobs(Array.isArray(res) ? res : []);
  };

  useEffect(() => {
    fetchJobs();
  }, []);

  const handleEdit = job => {
    setEditId(job.id);
    setEditForm({ ...job, applied_date: job.applied_date.slice(0, 16) });
  };

  const handleEditChange = e => setEditForm({ ...editForm, [e.target.name]: e.target.value });

  const handleUpdate = async e => {
    e.preventDefault();
    const res = await updateJob(editId, editForm);
    if (res.id) {
      setMessage('Job updated!');
      setEditId(null);
      fetchJobs();
    } else {
      setMessage(res.detail || 'Failed to update job');
    }
  };

  const handleDelete = async id => {
    await deleteJob(id);
    fetchJobs();
  };

  return (
    <div>
      <h2>Jobs</h2>
      {jobs.length === 0 && <div>No jobs found.</div>}
      <ul>
        {jobs.map(job => (
          <li key={job.id} style={{ marginBottom: 10 }}>
            {editId === job.id ? (
              <form onSubmit={handleUpdate}>
                <input name="title" value={editForm.title} onChange={handleEditChange} required />
                <input name="company" value={editForm.company} onChange={handleEditChange} required />
                <select name="status" value={editForm.status} onChange={handleEditChange} required>
                  <option value="applied">Applied</option>
                  <option value="interviewing">Interviewing</option>
                  <option value="offered">Offered</option>
                </select>
                <input name="applied_date" type="datetime-local" value={editForm.applied_date} onChange={handleEditChange} required />
                <input name="notes" value={editForm.notes} onChange={handleEditChange} />
                <button type="submit">Save</button>
                <button type="button" onClick={() => setEditId(null)}>Cancel</button>
              </form>
            ) : (
              <>
                <b>{job.title}</b> at <b>{job.company}</b> | Status: {job.status} | Applied: {job.applied_date.slice(0, 16)}<br />
                Notes: {job.notes}
                <br />
                <button onClick={() => handleEdit(job)}>Edit</button>
                <button onClick={() => handleDelete(job.id)}>Delete</button>
              </>
            )}
          </li>
        ))}
      </ul>
      <div>{message}</div>
    </div>
  );
}

export default JobList;
