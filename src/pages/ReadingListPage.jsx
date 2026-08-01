import React, { useEffect, useState } from 'react';
import API from '../api';
import { Plus, Search } from 'lucide-react';

const ReadingListPage = () => {
  const [readingLists, setReadingLists] = useState([]);
  const [loading, setLoading] = useState(true);
  const [search, setSearch] = useState('');

  const fetchReadingLists = async () => {
    try {
      const res = await API.get('/reading_lists');
      setReadingLists(res.data);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchReadingLists();
  }, []);

  const filteredLists = readingLists.filter(list => list.book_title.toLowerCase().includes(search.toLowerCase()));

  return (
    <div className="animate-fade-in-up p-6">
      <h1 className="text-2xl font-bold text-slate-900 dark:text-slate-100 mb-4">Reading Lists</h1>
      <div className="flex mb-4">
        <input type="text" value={search} onChange={e => setSearch(e.target.value)} placeholder="Search reading lists..." className="input flex-1" />
        <button className="ml-2 px-4 py-2 rounded-lg text-white bg-gradient-to-r from-indigo-500 to-violet-500 hover:opacity-90 active:scale-[0.97] transition-all duration-150">
          <Plus size={16} /> Add List
        </button>
      </div>
      {loading ? (
        <div className="space-y-3">
          {[...Array(5)].map((_, i) => (
            <div key={i} className="skeleton h-16" />
          ))}
        </div>
      ) : (
        <div className="divide-y divide-slate-100 dark:divide-slate-700">
          {filteredLists.length > 0 ? (
            filteredLists.map((list, index) => (
              <div key={list.id} className="py-4 flex justify-between items-center">
                <div>
                  <h2 className="text-lg font-semibold text-slate-900 dark:text-white">{list.book_title}</h2>
                  <p className="text-sm text-slate-500 dark:text-slate-400">by {list.book_author}</p>
                </div>
                <button className="text-red-500 hover:underline">Delete</button>
              </div>
            ))
          ) : (
            <p className="text-center text-slate-500 dark:text-slate-400">No results found</p>
          )}
        </div>
      )}
    </div>
  );
};

export default ReadingListPage;