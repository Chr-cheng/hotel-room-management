package com.hotel.common.exception;

import com.hotel.common.ApiResult;
import java.util.Map;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.validation.FieldError;
import org.springframework.http.converter.HttpMessageNotReadableException;
import org.springframework.web.bind.MethodArgumentNotValidException;
import org.springframework.web.method.annotation.MethodArgumentTypeMismatchException;
import org.springframework.web.servlet.resource.NoResourceFoundException;

import java.time.DateTimeException;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;

@RestControllerAdvice
public class GlobalExceptionHandler {

    private static final Logger log = LoggerFactory.getLogger(GlobalExceptionHandler.class);

    /** 字段名到中文名称的映射，校验失败时给用户看中文提示而不是英文字段名。 */
    private static final Map<String, String> FIELD_LABELS = Map.ofEntries(
            Map.entry("username", "账号"), Map.entry("password", "密码"),
            Map.entry("realName", "姓名"), Map.entry("phone", "电话"),
            Map.entry("roleName", "角色名称"), Map.entry("description", "说明"),
            Map.entry("permissionName", "权限名称"), Map.entry("permissionCode", "权限编码"),
            Map.entry("name", "姓名"), Map.entry("idCardNo", "身份证号"),
            Map.entry("memberLevel", "会员等级"), Map.entry("typeName", "房型名称"),
            Map.entry("basePrice", "基础房价"), Map.entry("capacity", "可住人数"),
            Map.entry("roomNo", "房号"), Map.entry("floor", "楼层"),
            Map.entry("roomTypeId", "房型"), Map.entry("goodsName", "商品名称"),
            Map.entry("salePrice", "售价"), Map.entry("stockQty", "库存数量"),
            Map.entry("status", "状态"), Map.entry("ids", "编号列表"),
            Map.entry("customerId", "顾客"), Map.entry("expectedCheckOut", "预计离店时间"),
            Map.entry("paymentType", "款项类型"), Map.entry("amount", "金额"),
            Map.entry("payMethod", "支付方式"), Map.entry("goodsId", "商品"),
            Map.entry("quantity", "数量"), Map.entry("fromRoomId", "原客房"),
            Map.entry("toRoomId", "目标客房"), Map.entry("roomId", "客房"),
            Map.entry("taskType", "任务类型"), Map.entry("assigneeId", "处理人"),
            Map.entry("startDate", "开始日期"), Map.entry("endDate", "结束日期"),
            Map.entry("nightlyPrice", "每晚价格"), Map.entry("content", "投诉内容"),
            Map.entry("handlerId", "处理人"), Map.entry("result", "处理结果"),
            Map.entry("plannedCheckIn", "计划到店时间"), Map.entry("plannedCheckOut", "计划离店时间"),
            Map.entry("roomCount", "预订间数"), Map.entry("roomIds", "客房"),
            Map.entry("guestCustomerIds", "同住顾客"), Map.entry("reservationId", "预订单"));

    @ExceptionHandler(BusinessException.class)
    public ApiResult<Void> handleBusiness(BusinessException e) {
        return ApiResult.fail(e.getCode(), e.getMessage());
    }

    /** 参数校验失败返回 400 并用中文指出第一个不合法字段，而不是笼统的 500 或英文报错。 */
    @ExceptionHandler(MethodArgumentNotValidException.class)
    public ApiResult<Void> handleValidation(MethodArgumentNotValidException e) {
        String message = e.getBindingResult().getFieldErrors().stream()
                .findFirst()
                .map(GlobalExceptionHandler::describe)
                .orElse("参数不合法");
        return ApiResult.fail(400, message);
    }

    private static String describe(FieldError error) {
        String label = FIELD_LABELS.getOrDefault(error.getField(), error.getField());
        String code = error.getCode() == null ? "" : error.getCode();
        return switch (code) {
            case "NotNull", "NotBlank", "NotEmpty" -> label + "不能为空";
            case "Positive" -> label + "必须大于 0";
            case "DecimalMin", "Min" -> label + "不能小于允许的最小值";
            case "Size" -> label + "长度不合法";
            case "Pattern" -> label + "格式不正确";
            default -> label + "不合法";
        };
    }

    /** 请求体格式错误（如日期为空拼出的 ":00"）返回 400，而不是 500。 */
    @ExceptionHandler(HttpMessageNotReadableException.class)
    public ApiResult<Void> handleUnreadable(HttpMessageNotReadableException e) {
        return ApiResult.fail(400, "参数格式不正确，请检查日期等字段是否填写完整");
    }

    /** 查询参数类型错误（如 year=abc）返回 400。 */
    @ExceptionHandler(MethodArgumentTypeMismatchException.class)
    public ApiResult<Void> handleTypeMismatch(MethodArgumentTypeMismatchException e) {
        return ApiResult.fail(400, "参数格式不正确：" + e.getName());
    }

    /** 日期参数超出范围（如 month=13）返回 400。 */
    @ExceptionHandler(DateTimeException.class)
    public ApiResult<Void> handleDateTime(DateTimeException e) {
        return ApiResult.fail(400, "日期参数不合法");
    }

    /** 接口不存在返回 404。 */
    @ExceptionHandler(NoResourceFoundException.class)
    public ApiResult<Void> handleNoResource(NoResourceFoundException e) {
        return ApiResult.fail(404, "接口不存在");
    }

    @ExceptionHandler(Exception.class)
    public ApiResult<Void> handleUnknown(Exception e) {
        log.error("未处理异常", e);
        return ApiResult.fail(500, "服务器内部错误");
    }
}
