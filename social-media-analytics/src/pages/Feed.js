import React, { useEffect, useState } from 'react';
import PostCard from '../components/PostCard';

const samplePosts = [
  {
    id: 1,
    title: 'Exploring the new features of React 18',
    comments: ['Great post!', 'Very informative!', 'Love the new features!'],
  },
  {
    id: 2,
    title: 'Why JavaScript is still relevant in 2025',
    comments: ['JS is the backbone of the web', 'Still learning JS myself!', 'Nice insights!'],
  },
  {
    id: 3,
    title: 'CSS Grid vs Flexbox: Which one should you use?',
    comments: ['Flexbox is easier to learn', 'Grid is more powerful for complex layouts'],
  },
  {
    id: 4,
    title: 'Top 5 JavaScript Frameworks to Learn in 2025',
    comments: ['Vue.js is underrated', 'React is still the best for web apps'],
  },
  {
    id: 5,
    title: 'The Future of Web Development: Trends to Watch',
    comments: ['AI will change everything', 'WebAssembly is exciting!', 'Looking forward to the future of dev'],
  },
];

function Feed() {
  const [posts, setPosts] = useState([]);

  useEffect(() => {
    setPosts(samplePosts.reverse()); 
  }, []);

  return (
    <div>
      <h2>Feed</h2>
      {posts.length > 0 ? (
        posts.map((post, index) => (
          <PostCard key={index} post={post} />
        ))
      ) : (
        <p>No posts available</p>
      )}
    </div>
  );
}

export default Feed;
