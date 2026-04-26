const addButton = document.getElementById("add-task-btn");
const taskInput = document.getElementById("task-input");

addButton.addEventListener("click", function(event) {
    if (taskInput.value.trim() === "") {
        event.preventDefault();
        alert("Please enter a cleaning task before submitting.");
    }
});

const tasks = document.querySelectorAll(".task-item");
tasks.forEach(function(task) {
    const checkbox = task.querySelector(".task-checkbox");
   
    checkbox.addEventListener("change", function() {
        if (checkbox.checked) {
            task.classList.add("completed");
        } else {
            task.classList.remove("completed");
        }
});
});