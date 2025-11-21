/* ===================================================================
 * TaskMaster Pro - CS50x Final Project
 * Interactive JavaScript Features
 * =================================================================== */

document.addEventListener('DOMContentLoaded', () => {
    // -----------------------------------------------------------------
    // 1. Flash Message Auto-Hide
    // -----------------------------------------------------------------
    const flashMessages = document.querySelectorAll('.flash');
    flashMessages.forEach(message => {
        setTimeout(() => {
            message.style.opacity = '0';
            message.style.height = '0';
            message.style.padding = '0 1.5rem';
            message.style.marginBottom = '0';
            message.style.overflow = 'hidden';
            message.style.transition = 'all 0.5s ease';
            setTimeout(() => message.remove(), 500);
        }, 5000); // Auto-hide after 5 seconds
    });

    // -----------------------------------------------------------------
    // 2. Modal Functionality (Edit Task)
    // -----------------------------------------------------------------
    const editModal = document.getElementById('edit-task-modal');
    const editButtons = document.querySelectorAll('.edit-task-btn');
    const closeButton = document.querySelector('.close-btn');
    const cancelButton = document.getElementById('cancel-edit-btn');
    const editForm = document.getElementById('edit-task-form');
    const editTitle = document.getElementById('edit-title');
    const editDescription = document.getElementById('edit-description');
    const editPriority = document.getElementById('edit-priority');
    const editDueDate = document.getElementById('edit-due-date');

    // Function to open the modal and fetch task data
    const openModal = async (taskId) => {
        try {
            const response = await fetch(`/api/task/${taskId}`);
            if (!response.ok) {
                throw new Error('Failed to fetch task details');
            }
            const task = await response.json();

            // Populate the form fields
            editTitle.value = task.title;
            editDescription.value = task.description || '';
            editPriority.value = task.priority;
            editDueDate.value = task.due_date || '';

            // Update the form action URL
            editForm.action = `/edit/${taskId}`;

            // Open the modal
            editModal.classList.add('open');
            document.body.style.overflow = 'hidden'; // Prevent scrolling background
        } catch (error) {
            console.error('Error opening modal:', error);
            // Optionally show a flash message to the user
        }
    };

    // Function to close the modal
    const closeModal = () => {
        editModal.classList.remove('open');
        document.body.style.overflow = ''; // Restore scrolling
    };

    // Event listeners for opening the modal
    editButtons.forEach(button => {
        button.addEventListener('click', (e) => {
            e.preventDefault();
            const taskId = button.dataset.taskId;
            openModal(taskId);
        });
    });

    // Event listeners for closing the modal
    closeButton?.addEventListener('click', closeModal);
    cancelButton?.addEventListener('click', closeModal);
    editModal?.addEventListener('click', (e) => {
        if (e.target === editModal) {
            closeModal();
        }
    });

    // Close modal on Escape key press
    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && editModal?.classList.contains('open')) {
            closeModal();
        }
    });

    // -----------------------------------------------------------------
    // 3. Quick Add Task Shortcut (Ctrl/Cmd + K)
    // -----------------------------------------------------------------
    const addTaskInput = document.getElementById('title');
    if (addTaskInput) {
        document.addEventListener('keydown', (e) => {
            // Check for Ctrl+K or Cmd+K
            if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
                e.preventDefault(); // Prevent browser's default action (e.g., search focus)
                addTaskInput.focus();
            }
        });
    }

    // -----------------------------------------------------------------
    // 4. Delete Confirmation
    // -----------------------------------------------------------------
    const deleteForms = document.querySelectorAll('.delete-task-form');
    deleteForms.forEach(form => {
        form.addEventListener('submit', (e) => {
            const confirmMessage = form.dataset.confirmMessage || 'Are you sure you want to delete this task?';
            if (!confirm(confirmMessage)) {
                e.preventDefault();
            }
        });
    });

    // -----------------------------------------------------------------
    // 5. Language Switcher Active State
    // -----------------------------------------------------------------
    const langButtons = document.querySelectorAll('.lang-btn');
    const currentLang = document.body.dataset.currentLang;

    langButtons.forEach(button => {
        button.classList.remove('active');
        if (button.dataset.lang === currentLang) {
            button.classList.add('active');
        }
    });
});
