/**
 * procedure-list.js
 * 対応: app/templates/procedure/list.html
 * 手続き・申請一覧画面の処理
 */
(function ($) {
    'use strict';

    $(function () {
        initSearch();
        initCards();
    });

    function initSearch() {
        var $searchInput = $('#procedure-catalog-search-input');
        if ($searchInput.length > 0) {
            $searchInput.on('input', function () {
                // TODO: 検索フィルタリング
            });
            $searchInput.on('search', function () {
                // TODO: 検索実行
            });
        }
    }

    function initCards() {
        var $cards = $('.procedure-catalog__cards .procedure-catalog-card');
        $cards.each(function () {
            var $card = $(this);
            $card.on('click', function () {
                var categoryName = $.trim($card.find('.procedure-catalog-card__title').text());
                // TODO: カテゴリに応じた手続き一覧へ遷移
            });
        });
    }
})(jQuery);
