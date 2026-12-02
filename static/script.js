const contentBox = document.getElementById("content");
const charCount = document.getElementById("charCount");

if (contentBox && charCount) {
    const updateCount = () => {
        const count = contentBox.value.length;
        charCount.textContent = `${count} character${count === 1 ? "" : "s"}`;
    };
    contentBox.addEventListener("input", updateCount);
    updateCount();
}

const modal = document.getElementById("editModal");
const editForm = document.getElementById("editForm");
const editTitle = document.getElementById("editTitle");
const editContent = document.getElementById("editContent");
const closeModal = document.getElementById("closeModal");

document.querySelectorAll(".edit-btn").forEach((button) => {
    button.addEventListener("click", () => {
        const id = button.dataset.id;
        editTitle.value = button.dataset.title;
        editContent.value = button.dataset.content;
        editForm.action = `/notes/${id}/edit`;
        modal.classList.add("open");
        modal.setAttribute("aria-hidden", "false");
        editTitle.focus();
    });
});

function hideModal() {
    modal.classList.remove("open");
    modal.setAttribute("aria-hidden", "true");
}

closeModal.addEventListener("click", hideModal);
modal.addEventListener("click", (event) => {
    if (event.target === modal) hideModal();
});
document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") hideModal();
});
