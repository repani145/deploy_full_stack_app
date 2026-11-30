// on_delete.js
// import { axiosInstance } from '../axiosInstance';
import axiosInstance from "../urls";

export const useDeleteTask = () => {
    const deleteTask = async (taskId) => {
        try {
            const response = await axiosInstance.delete(`/tasks/${taskId}/`);
            return response.data; // Return the response data
        } catch (error) {
            console.error('Error deleting task:', error);
            throw error; // Rethrow the error to be handled by the caller
        }
    };

    return { deleteTask };
}

