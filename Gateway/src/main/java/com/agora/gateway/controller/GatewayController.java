package com.agora.gateway.controller;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import com.agora.gateway.service.AuthService;

@RestController
@RequestMapping("/auth")
public class GatewayController {
    private AuthService authService;

    public GatewayController(AuthService authService) {
        this.authService = authService;
    }

    @GetMapping("/connexion")
    public String connexion() {
        return authService.callAuthService();
    }

    @GetMapping("/inscription")
    public String inscription() {
        return authService.callAuthService();
    }
}
