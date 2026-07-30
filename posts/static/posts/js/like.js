function getCookie(name) {
    let cookieValue = null;

    if (document.cookie && document.cookie !== "") {
        const cookies = document.cookie.split(";");

        for (let cookie of cookies) {
            cookie = cookie.trim();

            if (cookie.startsWith(name + "=")) {
                cookieValue = decodeURIComponent(
                    cookie.substring(name.length + 1)
                );
                break;
            }
        }
    }

    return cookieValue;
}

document.addEventListener("DOMContentLoaded", () => {

    const button = document.getElementById("like-button");

    if (!button) {
        return;
    }

    const counter = document.getElementById("likes-count");

    button.addEventListener("click", async () => {

        const postId = button.dataset.postId;
        const liked = button.dataset.liked === "true";

        const url = liked
            ? `/api/posts/${postId}/unlike/`
            : `/api/posts/${postId}/like/`;

        try {

            const response = await fetch(url, {
                method: "POST",
                headers: {
                    "X-CSRFToken": getCookie("csrftoken"),
                },
                credentials: "same-origin",
            });

            if (!response.ok) {
                throw new Error("Ошибка запроса");
            }

            const data = await response.json();

            counter.textContent = `Лайков: ${data.likes_count}`;

            if (data.liked) {

                button.dataset.liked = "true";

                button.textContent = "Убрать лайк";

                button.classList.remove("btn-primary");
                button.classList.add("btn-danger");

            } else {

                button.dataset.liked = "false";

                button.textContent = "Лайк";

                button.classList.remove("btn-danger");
                button.classList.add("btn-primary");

            }

        } catch (error) {

            alert("Не удалось выполнить действие.");

            console.error(error);

        }

    });

});