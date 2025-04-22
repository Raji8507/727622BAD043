import React from 'react';

function UserCard({ user }) {
  return (
    <div className="card mb-3">
      <div className="card-body">
        <h5 className="card-title">{user.name}</h5>
        <p className="card-text">Comments: {user.commentsCount}</p>
      </div>
    </div>
  );
}

export default UserCard;
