const addButton = document.getElementById("add-task-btn");
const taskInput = document.getElementById("task-input");

addButton.addEventListener("click", function(event) {
    if (taskInput.value.trim() === "") {
        event.preventDefault();
        alert("Please enter a task before submitting.");
    }
});