import axios from 'axios';

const axiosInstance = axios.create({
  baseURL: 'http://20.244.56.144/evaluation-service',
  headers: {
    'Content-Type': 'application/json',
    Authorization: 'Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJNYXBDbGFpbXMiOnsiZXhwIjoxNzQ1MzAxODc0LCJpYXQiOjE3NDUzMDE1NzQsImlzcyI6IkFmZm9yZG1lZCIsImp0aSI6IjcwMDIxNmQ3LTE3ZGItNDFjMC04MGRmLTQ3NDQ4NGZmMzE0OSIsInN1YiI6IjcyNzYyMmJhZDA0M0BtY2V0LmluIn0sImVtYWlsIjoiNzI3NjIyYmFkMDQzQG1jZXQuaW4iLCJuYW1lIjoicmFqZXNod2FyaSBiIiwicm9sbE5vIjoiNzI3NjIyYmFkMDQzIiwiYWNjZXNzQ29kZSI6Imp0QnV6dSIsImNsaWVudElEIjoiNzAwMjE2ZDctMTdkYi00MWMwLTgwZGYtNDc0NDg0ZmYzMTQ5IiwiY2xpZW50U2VjcmV0IjoiZEVCRktjV1hzaktieHd2ciJ9.jX9DaMG_hNDyJkRDaECvE6vCo0CXq7vA5opxidkG45s'
  },
});

export default axiosInstance;
