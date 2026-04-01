// Page fully load hone ke baad run hoga
$(document).ready(function () {

    var messageBox = $("#message");

    // Agar message exist karta hai tabhi chale
    if (messageBox.length) {

        // 2 second wait karega
        setTimeout(function () {

            // 500ms me smooth fade out
            messageBox.fadeOut(500);

        }, 2000);
    }

});