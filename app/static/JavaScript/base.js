/**
 * base.js
 * 対応: app/templates/honorific/home-screen-base.html
 * 共通レイアウト（ヘッダー・フッター）の処理
 */
(function ($) {
    'use strict';

    $(function () {
        initHeader();
        initFooter();
    });

    function initHeader() {
        // ヘッダーの通知・プロフィール画像クリック等
        var $notificationsImg = $('.home-header__action--notification');
        var $profileImg = $('.home-header__action--profile');
        if ($notificationsImg.length > 0) {
            $notificationsImg.on('click', function () {
                // TODO: 通知一覧への遷移
            });
        }
        if ($profileImg.length > 0) {
            $profileImg.on('click', function () {
                // TODO: プロフィール画面への遷移
            });
        }
    }

    function initFooter() {
        var $items = $('.home-footer-nav__item[data-nav-key]');
        if ($items.length === 0) return;

        var path = window.location.pathname;
        var activeKey = 'management';

        if (path === '/procedure' || path.startsWith('/procedure/')) {
            activeKey = 'procedure';
        } else if (path.startsWith('/facility')) {
            activeKey = 'facility';
        }

        $items.each(function () {
            var $item = $(this);
            var isActive = $item.data('navKey') === activeKey;
            $item.toggleClass('is-active', isActive);
            if (isActive) {
                $item.attr('aria-current', 'page');
            } else {
                $item.removeAttr('aria-current');
            }
        });
    }
})(jQuery);
