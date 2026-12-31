package com.agora.gateway.controller;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import com.agora.gateway.service.AuthService;
import com.agora.gateway.service.CatalogueService;
import com.agora.gateway.service.EnchereService;
import com.agora.gateway.service.InventaireService;
import com.agora.gateway.service.NotificationService;
import com.agora.gateway.service.PortefeuilleService;

@RestController
@RequestMapping("/gateway")
public class GatewayController {
    private AuthService authService;
    private CatalogueService catalogueService;
    private EnchereService enchereService;
    private InventaireService inventaireService;
    private NotificationService notificationService;
    private PortefeuilleService portefeuilleService;

    public GatewayController(AuthService authService, CatalogueService catalogueService,
            EnchereService enchereService, InventaireService inventaireService,
            NotificationService notificationService, PortefeuilleService portefeuilleService) {
        this.authService = authService;
        this.catalogueService = catalogueService;
        this.enchereService = enchereService;
        this.inventaireService = inventaireService;
        this.notificationService = notificationService;
        this.portefeuilleService = portefeuilleService;
    }

    @GetMapping("/auth/connexion")
    public String connexion() {
        return authService.callAuthService();
    }

    @GetMapping("/auth/inscription")
    public String inscription() {
        return authService.callAuthService();
    }
}
