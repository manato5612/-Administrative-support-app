/**
 * account-new-account-confirmation.js
 * 対応: app/templates/account/new-account-confirmation.html
 * アカウント登録確認画面の処理
 */
(function ($) {
    'use strict';

    $(function () {
        initNavigation();
        initPasswordToggle();
        initSubmitButton();
    });

    function initNavigation() {
        var $backBtn = $('#back-btn-navi');
        var $closeBtn = $('#close-btn-navi');
        if ($backBtn.length > 0) {
            $backBtn.on('click', function () {
                window.history.back();
            });
        }
        if ($closeBtn.length > 0) {
            $closeBtn.on('click', function () {
                window.location.href = '/opening';
            });
        }
    }

    function initPasswordToggle() {
        $('.toggle-password[data-value]').each(function () {
            var $btn = $(this);
            var targetId = $btn.attr('data-target');
            var $target = $('#' + targetId);
            var value = $btn.attr('data-value') || '';
            var masked = '•••••••••••';
            var visible = false;
            if ($target.length === 0) return;
            $btn.on('click', function () {
                visible = !visible;
                $target.text(visible ? value : masked);
                $btn.toggleClass('is-visible', visible);
                $btn.attr('aria-label', visible ? 'パスワードを隠す' : 'パスワードを表示');
            });
        });
    }

    function initSubmitButton() {
        // 確認画面は常にボタンを有効化する
        var $btn = $('#next-btn');
        if ($btn.length > 0) {
            $btn.addClass('is-enabled').prop('disabled', false);
        }
    }
})(jQuery);
