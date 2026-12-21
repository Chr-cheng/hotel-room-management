package com.hotel.common;

/**
 * 全组统一返回结构，各模块接口都返回这个类型，前端 common 请求封装按此解析。
 */
public record ApiResult<T>(int code, String message, T data) {

    public static <T> ApiResult<T> ok(T data) {
        return new ApiResult<>(0, "ok", data);
    }

    public static <T> ApiResult<T> fail(int code, String message) {
        return new ApiResult<>(code, message, null);
    }
}
