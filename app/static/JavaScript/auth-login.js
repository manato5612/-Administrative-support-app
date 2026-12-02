/**
 * auth-login.js
 * 対応: app/templates/auth/login.html
 * ログイン画面の処理
 */
(function ($) {
    'use strict';

    $(function () {
        initLoginForm();
        initPasswordToggle();
    });

    function initLoginForm() {
        var $form = $('.login-form');
        if ($form.length === 0) return;

        $form.on('submit', function () {
            // クライアント側バリデーション（必要に応じて追加）
            // e.preventDefault();
        });

        // パスワードを忘れた方リンク
        var $forgotLink = $('.login-form__forgot-link');
        if ($forgotLink.length > 0) {
            $forgotLink.on('click', function (e) {
                e.preventDefault();
                // TODO: パスワードリセット画面への遷移
            });
        }
    }

    function initPasswordToggle() {
        var $input = $('#login-password-input');
        var $toggle = $('#login-password-toggle');
        if ($input.length === 0 || $toggle.length === 0) return;

        function syncPasswordIconState() {
            var isVisible = $input.attr('type') === 'text';
            $toggle.toggleClass('is-visible', isVisible);
        }

        syncPasswordIconState();

        $toggle.on('click', function () {
            var isPassword = $input.attr('type') === 'password';
            $input.attr('type', isPassword ? 'text' : 'password');
            syncPasswordIconState();
        });
    }
})(jQuery);
