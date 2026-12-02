/**
 * procedure-management.js
 * 対応: app/templates/main/procedure_management.html
 * 「編集」トグルでカード右端アイコンを切替
 */
(function ($) {
    'use strict';

    $(function () {
        var $toggle = $('[data-edit-toggle]');
        if ($toggle.length === 0) return;

        $toggle.on('click', function (e) {
            e.preventDefault();
            var $body = $('body');
            var isEditing = !$body.hasClass('is-editing');
            $body.toggleClass('is-editing', isEditing);
            $toggle.attr('aria-pressed', isEditing ? 'true' : 'false');
            $toggle.text(isEditing ? '完了' : '編集');
        });

        // 編集モード中はカード遷移を抑止（削除ボタン以外）
        $(document).on('click', '.procedure-dashboard-card__button', function (e) {
            if (!$('body').hasClass('is-editing')) return;
            if ($(e.target).closest('[data-delete-roadmap]').length > 0) return;
            e.preventDefault();
        });

        // 削除ボタン
        $(document).on('click', '[data-delete-roadmap]', function (e) {
            e.preventDefault();
            e.stopPropagation();

            var $btn = $(this);
            var $cardLink = $btn.closest('.procedure-dashboard-card__button');
            var docId = String($cardLink.attr('data-doc-id') || '').trim();
            var pdfName = String($cardLink.attr('data-pdf-name') || '').trim();
            var procId = String($cardLink.attr('data-proc-id') || '').trim();
            var displayId = String($cardLink.attr('data-display-id') || '').trim();

            $btn.prop('disabled', true);

            $.ajax({
                url: '/procedure-management/delete',
                method: 'POST',
                contentType: 'application/json',
                data: JSON.stringify({
                    doc_id: docId || null,
                    pdf_name: pdfName || null,
                    proc_id: procId || null,
                }),
            }).done(function (res) {
                if (!res || res.ok !== true) {
                    window.alert((res && res.error) ? res.error : '削除に失敗しました。');
                    return;
                }

                var $item = $btn.closest('[data-roadmap-item]');
                $item.remove();

                // 0件になったら空状態へ切り替え
                var $list = $('.procedure-dashboard-list');
                if ($list.find('[data-roadmap-item]').length === 0) {
                    $list.addClass('is-hidden');
                    $('.procedure-dashboard-empty').removeClass('is-hidden');
                }
            }).fail(function () {
                window.alert('削除に失敗しました。');
            }).always(function () {
                $btn.prop('disabled', false);
            });
        });
    });
})(jQuery);

