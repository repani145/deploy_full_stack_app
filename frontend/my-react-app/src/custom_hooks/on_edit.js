import axiosInstance from "../urls";

const useEditTask = () => {
  const editTask = async (taskId, updatedData) => {
    try {
        const response = await axiosInstance.put(`/tasks/${taskId}/`, updatedData);
        return response.data; // Return the response data
    } catch (error) {
        console.error('Error editing task:', error);
        throw error; // Rethrow the error to be handled by the caller
    }
    };

    return { editTask };
};

export default useEditTask;