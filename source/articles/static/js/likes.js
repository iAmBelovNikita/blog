function toggleLike(event, button) {
    event.preventDefault();
    event.stopPropagation();

    fetch(button.dataset.url, {method: "GET"})
        .then(function (response) {
            return response.json();
        })
        .then(function (data) {
            button.textContent = data.liked ? "Убрать лайк" : "Лайк";
            var counter = button.closest(".like-wrapper").querySelector(".like-count");
            counter.textContent = data.likes_count;
        });
}