// tasks_list.lsx
// need task list in table format along with edit,delete,update(pop up) buttons

const TasksList = ({ tasks, onEdit, onDelete }) => {
  return (
    <div className="tasks-list">

        <table className="tasks-table">
            <thead>
                <tr>
                    <th>ID</th> 
                    <th>Title</th>
                    <th>Description</th>
                    <th>Actions</th>
                </tr>
            </thead>
            <tbody>
                {tasks.map((task) => (
                    <tr key={task.id}>
                        <td>{task.id}</td>
                        <td>{task.title}</td>
                        <td>{task.description}</td>
                        <td>
                            <button onClick={() => onEdit(task)}>Edit</button>
                            <button onClick={() => onDelete(task.id)}>Delete</button>
                        </td>
                    </tr>
                ))}
            </tbody>
        </table>
    </div>
  );
};

export default TasksList;