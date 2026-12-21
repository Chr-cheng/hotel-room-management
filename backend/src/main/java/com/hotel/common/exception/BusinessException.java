package com.hotel.common.exception;

/**
 * 业务异常：各模块校验不通过时抛这个，由 GlobalExceptionHandler 统一转成 ApiResult。
 */
public class BusinessException extends RuntimeException {

    private final int code;

    public BusinessException(String message) {
        this(400, message);
    }

    public BusinessException(int code, String message) {
        super(message);
        this.code = code;
    }

    public int getCode() {
        return code;
    }
}
