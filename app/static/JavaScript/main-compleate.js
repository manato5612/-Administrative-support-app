/**
 * main-compleate.js
 * 対応: app/templates/main/compleate.html
 * 手続き完了画面の処理
 */
(function ($) {
    'use strict';

    $(function () {
        initHomeButton();
    });

    function initHomeButton() {
        var $homeBtn = $('.button input[type="submit"]');
        if ($homeBtn.length > 0) {
            $homeBtn.on('click', function (e) {
                e.preventDefault();
                window.location.href = '/';
            });
        }
    }
})(jQuery);
