document.querySelectorAll(".task-checkbox").forEach(checkbox => {
    checkbox.addEventListener("change", function() {
        const taskId = this.dataset.id;

        fetch(`/toggle/${taskId}`, {
            method: "POST"
        });

        // THIS PART = instant UI update
        const listItem = this.closest("li");
        listItem.classList.toggle("completed");
    });
});