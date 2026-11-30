// fetch all tasks from the backend API
import { useState, useEffect } from 'react';
import axiosInstance from '../urls';

const useFetchAllTasks = () => {
  const [tasks, setTasks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [isDataUpdated, setIsDataUpdated] = useState(false);


    useEffect(() => {
        const fetchTasks = async () => {
            try {
                const response = await axiosInstance.get('/tasks/');
                setTasks(response.data.data);
            } catch (error) {
                setError(error);
            } finally {
                setLoading(false);
            }
        };

        fetchTasks();
    }, [isDataUpdated]); // Re-run the effect when isDataUpdated changes

  return { tasks, loading, error , isDataUpdated, setIsDataUpdated};
}

export default useFetchAllTasks;
