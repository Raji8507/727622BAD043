import React, { useEffect, useState } from 'react';
import PostCard from '../components/PostCard';

function TrendingPosts() {
  const [posts, setPosts] = useState([]);

  useEffect(() => {
    const samplePosts = [
      { title: 'Post 1', body: 'This is post 1 content', comments: ['Good', 'Nice'] },
      { title: 'Post 2', body: 'This is post 2 content', comments: ['Awesome', 'Great'] },
      { title: 'Post 3', body: 'This is post 3 content', comments: ['Super', 'Amazing'] },
    ];
    const maxComments = Math.max(...samplePosts.map(post => post.comments.length));
    const trendingPosts = samplePosts.filter(post => post.comments.length === maxComments);
    setPosts(trendingPosts);
  }, []);

  return (
    <div>
      <h2 className="mt-4">Trending Posts</h2>
      {posts.map((post, index) => (
        <PostCard key={index} post={post} />
      ))}
    </div>
  );
}

export default TrendingPosts;
