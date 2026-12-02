/**
 * main-index.js
 * 対応: app/templates/main/index.html
 * 手続き中（メイン画面）の処理
 */
(function ($) {
    'use strict';

    $(function () {
        initProcedureCards();
    });

    function initProcedureCards() {
        $('.procedure_card_item').each(function () {
            $(this).on('click', function () {
                // TODO: 手続き詳細画面への遷移
            });
        });
    }
})(jQuery);
