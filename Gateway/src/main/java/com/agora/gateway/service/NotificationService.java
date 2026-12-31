package com.agora.gateway.service;

import org.springframework.stereotype.Service;

import io.github.resilience4j.circuitbreaker.annotation.CircuitBreaker;

@Service
public class NotificationService {
    private static final String SERVICE_NAME = "notification_service";

    @CircuitBreaker(name = SERVICE_NAME, fallbackMethod = "")
    public String callAuthService() {
        return "Service notification appelé";
    }

    public String fallbackResponse(Exception ex) {
        return "Fallback response : " + ex.getMessage();
    }
}
