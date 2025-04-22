import React, { useEffect, useState } from 'react';
import UserCard from '../components/UserCard';

function TopUsers() {
  const [users, setUsers] = useState([]);

  useEffect(() => {
    const sampleUsers = [
      { name: 'User 1', commentsCount: 50 },
      { name: 'User 2', commentsCount: 75 },
      { name: 'User 3', commentsCount: 30 },
      { name: 'User 4', commentsCount: 80 },
      { name: 'User 5', commentsCount: 90 },
    ];
    setUsers(sampleUsers.sort((a, b) => b.commentsCount - a.commentsCount));
  }, []);

  return (
    <div>
      <h2 className="mt-4">Top 5 Users</h2>
      {users.map((user, index) => (
        <UserCard key={index} user={user} />
      ))}
    </div>
  );
}

export default TopUsers;
