import React from 'react';
import { useNavigate, Link } from 'react-router-dom';
import API from '../api';

const parseError = (err) => {
  if (!err.response) return null;
  const detail = err.response?.data?.detail;
  if (!detail) return 'Something went wrong. Please try again.';
  if (typeof detail === 'string') return detail;
  if (Array.isArray(detail)) return detail.map(d => d.msg).join(', ');
  return 'Something went wrong. Please try again.';
};

const UserPage = () => {
  const [user, setUser] = React.useState(null);
  const [loading, setLoading] = React.useState(true);
  const [error, setError] = React.useState(null);
  const navigate = useNavigate();

  const fetchUser = async () => {
    setLoading(true);
    setError(null);
    try {
      const res = await API.get('/auth/me');
      setUser(res.data);
    } catch (err) {
      setError(parseError(err));
    } finally {
      setLoading(false);
    }
  };

  React.useEffect(() => {
    fetchUser();
  }, []);

  if (loading) return <div>Loading...</div>;
  if (error) return <div className="text-red-600">{error}</div>;

  return (
    <div className="min-h-screen bg-slate-50 dark:bg-slate-900 flex items-center justify-center p-4 relative overflow-hidden">
      <div className="w-full max-w-md">
        <div className="text-center mb-8">
          <h1 className="text-2xl font-bold text-slate-900 dark:text-white">User Profile</h1>
          <p className="text-slate-500 dark:text-slate-400 text-sm mt-1">Welcome back, {user.username}!</p>
        </div>
        <div className="bg-white dark:bg-slate-800 border-2 border-slate-900 dark:border-slate-100 rounded-md p-6 space-y-4 shadow-[3px_3px_0_#0f172a] dark:shadow-[3px_3px_0_#e2e8f0]">
          <div>
            <p className="text-xs font-medium text-slate-700 dark:text-slate-300">Username</p>
            <p className="text-lg font-bold text-slate-900 dark:text-white">{user.username}</p>
          </div>
          <div>
            <p className="text-xs font-medium text-slate-700 dark:text-slate-300">Reading Lists</p>
            <ul className="list-disc list-inside">
              {user.reading_lists.map((list, index) => (
                <li key={index} className="text-slate-600 dark:text-slate-400">{list}</li>
              ))}
            </ul>
          </div>
          <Link to="/dashboard" className="px-4 py-2 rounded-md border-2 border-slate-900 dark:border-slate-100 bg-blue-500 text-white font-bold shadow-[3px_3px_0_#0f172a] dark:shadow-[3px_3px_0_#e2e8f0] hover:shadow-[4px_4px_0_#0f172a] dark:hover:shadow-[4px_4px_0_#e2e8f0] active:shadow-none active:translate-x-0.5 active:translate-y-0.5 transition-all duration-100">Go to Dashboard</Link>
        </div>
      </div>
    </div>
  );
};

export default UserPage;