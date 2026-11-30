
// base url
import axios from 'axios';

// export const VITE_BASE_URL = import.meta.env.VITE_BASE_URL || 'http://localhost:8000/api';
const axiosInstance = axios.create({
  baseURL: import.meta.env.VITE_BASE_URL || 'http://127.0.0.1:8000/api',
  headers: {
    'Content-Type': 'application/json',
  },
});

export default axiosInstance;