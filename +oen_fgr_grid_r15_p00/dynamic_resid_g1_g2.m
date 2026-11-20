function [residual, g1, g2] = dynamic_resid_g1_g2(T, y, x, params, steady_state, it_, T_flag)
% function [residual, g1, g2] = dynamic_resid_g1_g2(T, y, x, params, steady_state, it_, T_flag)
%
% Wrapper function automatically created by Dynare
%

    if T_flag
        T = oen_fgr_grid_r15_p00.dynamic_g2_tt(T, y, x, params, steady_state, it_);
    end
    [residual, g1] = oen_fgr_grid_r15_p00.dynamic_resid_g1(T, y, x, params, steady_state, it_, false);
    g2       = oen_fgr_grid_r15_p00.dynamic_g2(T, y, x, params, steady_state, it_, false);

end
