$(function() {
    $('#id_phone').inputmask({
        mask: "+7 (999) 999-99-99",
        placeholder: "_",
        clearMaskOnLostFocus: false,
        showMaskOnHover: false,
        oncomplete: function() {
            // Очищаем ошибку при правильном заполнении
            $(this).removeClass('is-invalid');
            $(this).parent().find('.invalid-feedback').remove();
        }
    });
});