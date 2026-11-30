import useFetchAllTasks from '../custom_hooks/fetch_all_tasks';
import { useDeleteTask } from '../custom_hooks/on_delete';
import useEditTask from '../custom_hooks/on_edit';

import TasksList from './tasks_list';
import Navbar from './navbar';

const MainPage = () => {
  const { deleteTask } = useDeleteTask();
    const { tasks, loading, error , isDataUpdated, setIsDataUpdated} = useFetchAllTasks();
    const { editTask } = useEditTask();
    

    const handleDelete = async (taskId) => {
        try {
            await deleteTask(taskId);
            setIsDataUpdated((updated) => !updated); // Trigger a re-fetch of tasks
            // Optionally, you can refetch the tasks or update the state to remove the deleted task from the list
        } catch (error) {
            console.error('Error deleting task:', error);
        }
    };

    const handleEdit = async (taskId, updatedData) => {
        try {
            await editTask(taskId, updatedData);
            setIsDataUpdated((updated) => !updated); // Trigger a re-fetch of tasks
            // Optionally, you can refetch the tasks or update the state to reflect the edited task
        } catch (error) {
            console.error('Error editing task:', error);
        }
    };

    if (loading) {
        return <div>Loading...</div>;
    }

    if (error) {
        return <div>Error: {error.message}</div>;
    }
    
    return (
        <div>
            <Navbar />
            <h1>Tasks List</h1>
            <TasksList tasks={tasks} onDelete={handleDelete} onEdit={handleEdit} />
        </div>
    );
}

export default MainPage;