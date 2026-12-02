/**
 * main-roadmap-creating.js
 * 対応: app/templates/main/roadmap-creating.html
 * 3秒後にロードマップへ自動遷移
 */
(function ($) {
    'use strict';

    document.addEventListener('DOMContentLoaded', function () {
        var base = document.body.getAttribute('data-next-url') || '/roadmap';
        var flowKey = (typeof window.FLOW_KEY === 'string' && window.FLOW_KEY)
            ? window.FLOW_KEY
            : null;
        var targetUrl = flowKey
            ? (base + (base.indexOf('?') === -1 ? '?' : '&') + 'flow_key=' + encodeURIComponent(flowKey))
            : base;
        window.setTimeout(function () {
            window.location.href = targetUrl;
        }, 3000);
    });
})(jQuery);
